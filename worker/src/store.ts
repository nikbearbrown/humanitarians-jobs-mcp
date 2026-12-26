// Read-only queries over the pinned slice in D1. Every served record is precomputed by
// scripts/build_slice.py (record_json), so the field allowlist lives in one place. This file
// does search, ranking, paging and the zero / incomplete / unavailable distinctions.

/** The subset of D1 used here; tests supply a node:sqlite shim with the same shape. */
export interface SqlDb {
  prepare(query: string): SqlStatement;
}
export interface SqlStatement {
  bind(...values: unknown[]): SqlStatement;
  all<T = Record<string, unknown>>(): Promise<{ results: T[] }>;
  first<T = Record<string, unknown>>(): Promise<T | null>;
}

export const PAGE_DEFAULT = 5;
export const PAGE_CAP = 25;
export const CAREERS_NOTE = "A careers page is a place to look, not evidence of an opening, including an internship or co-op.";
export const RANKING = "Most query terms matched first, then verified focus tag > name > description, then id A-Z. No size, fame or popularity signal.";

export type Source = { source_url: string; checked_at: string };
type Field<T> = { status: string; value: T | null; sources?: Source[]; label?: string };
export type Route = {
  url: string;
  route_status: string;
  kind: string;
  whose: string;
  link_check: string;
  link_checked_at: string | null;
  scope: string | null;
  sources: Source[];
  note: string;
};
export type OrgRecord = {
  id: string;
  type: string;
  record_source: string;
  name: Field<string>;
  website: Field<string>;
  description: Field<string> & { label?: string };
  locations: Field<{ city: string; region: string | null; country_code: string | null; sources: Source[] }[]>;
  focus: Field<string[]>;
  part_of: Field<{ id: string; name: string | null }>;
  careers: { status: string; routes: Route[] };
  internship_program: { status: string; note: string };
  not_served: Record<string, { status: string; note: string }>;
};

export type Meta = {
  snapshot: { snapshot_id: string; scope: string; source: { dataset: string; commit: string; dataset_snapshot_date: string } };
  counts: Record<string, unknown> & { organizations: number };
  facets: { organization_types: string[]; cities: string[]; topics: string[] };
};

export type Row = {
  id: string;
  type: string;
  name: string;
  city: string | null;
  region: string | null;
  country_code: string | null;
  description: string | null;
  focus_tags: string | null;
  focus_status: string;
  record_json: string;
};

export class Unavailable extends Error {
  constructor(cause?: unknown) {
    super("data store unavailable", { cause });
    this.name = "Unavailable";
  }
}

export class Store {
  private metaCache?: Meta;
  constructor(private readonly db: SqlDb | undefined) {}

  async meta(): Promise<Meta> {
    if (this.metaCache) return this.metaCache;
    if (!this.db) throw new Unavailable();
    try {
      const { results } = await this.db.prepare("SELECT key, value FROM meta").all<{ key: string; value: string }>();
      const m = Object.fromEntries(results.map((r) => [r.key, JSON.parse(r.value)]));
      if (!m.snapshot?.snapshot_id) throw new Error("meta has no snapshot");
      this.metaCache = m as Meta;
      return this.metaCache;
    } catch (err) {
      throw new Unavailable(err);
    }
  }

  async rows(types: string[] | null): Promise<Row[]> {
    if (!this.db) throw new Unavailable();
    const cols = "id, type, name, city, region, country_code, description, focus_tags, focus_status, record_json";
    try {
      const stmt = types
        ? this.db.prepare(`SELECT ${cols} FROM organizations WHERE type IN (${types.map(() => "?").join(", ")}) ORDER BY id`).bind(...types)
        : this.db.prepare(`SELECT ${cols} FROM organizations ORDER BY id`);
      return (await stmt.all<Row>()).results;
    } catch (err) {
      throw new Unavailable(err);
    }
  }

  async organization(id: string): Promise<OrgRecord | null> {
    if (!this.db) throw new Unavailable();
    try {
      const row = await this.db.prepare("SELECT record_json FROM organizations WHERE id = ?").bind(id).first<{ record_json: string }>();
      return row ? (JSON.parse(row.record_json) as OrgRecord) : null;
    } catch (err) {
      throw new Unavailable(err);
    }
  }
}

// ---------- search helpers ----------

/** Words or "quoted phrases", lower-cased and de-duplicated. */
export function parseTerms(query: string): string[] {
  const terms: string[] = [];
  const re = /"([^"]+)"|(\S+)/g;
  for (const m of query.matchAll(re)) {
    const t = (m[1] ?? m[2]).toLowerCase().replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}]+$/gu, "").trim();
    if (t && !terms.includes(t)) terms.push(t);
  }
  return terms.slice(0, 10);
}

function escapeRe(s: string): string {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

/** Short terms (<4 chars, e.g. "ai") must be whole words; longer ones may be a word prefix ("robot" → "robotics"). */
export function termMatches(term: string, text: string | null | undefined): boolean {
  if (!text) return false;
  const body = escapeRe(term).replace(/\s+/g, "\\s+");
  const re = term.length < 4 ? new RegExp(`(^|[^\\p{L}\\p{N}])${body}($|[^\\p{L}\\p{N}])`, "iu") : new RegExp(`(^|[^\\p{L}\\p{N}])${body}`, "iu");
  return re.test(text);
}

const US_STATES: Record<string, string> = {
  AL: "Alabama", AK: "Alaska", AZ: "Arizona", AR: "Arkansas", CA: "California", CO: "Colorado", CT: "Connecticut",
  DE: "Delaware", DC: "District of Columbia", FL: "Florida", GA: "Georgia", HI: "Hawaii", ID: "Idaho", IL: "Illinois",
  IN: "Indiana", IA: "Iowa", KS: "Kansas", KY: "Kentucky", LA: "Louisiana", ME: "Maine", MD: "Maryland",
  MA: "Massachusetts", MI: "Michigan", MN: "Minnesota", MS: "Mississippi", MO: "Missouri", MT: "Montana",
  NE: "Nebraska", NV: "Nevada", NH: "New Hampshire", NJ: "New Jersey", NM: "New Mexico", NY: "New York",
  NC: "North Carolina", ND: "North Dakota", OH: "Ohio", OK: "Oklahoma", OR: "Oregon", PA: "Pennsylvania",
  RI: "Rhode Island", SC: "South Carolina", SD: "South Dakota", TN: "Tennessee", TX: "Texas", UT: "Utah",
  VT: "Vermont", VA: "Virginia", WA: "Washington", WV: "West Virginia", WI: "Wisconsin", WY: "Wyoming",
};

/** "Boston", "Massachusetts", "MA", "US" or "Cambridge, MA" → a predicate over a row's location. */
export function locationMatcher(input: string): (r: Pick<Row, "city" | "region" | "country_code">) => boolean {
  const parts = input.split(",").map((p) => p.trim().toLowerCase()).filter(Boolean);
  const norm = (p: string) => US_STATES[p.toUpperCase()]?.toLowerCase() ?? p;
  const one = (p: string, r: Pick<Row, "city" | "region" | "country_code">) =>
    [r.city, r.region, r.country_code].some((v) => v?.toLowerCase() === p || v?.toLowerCase() === norm(p));
  if (parts.length >= 2) {
    const [city, region] = parts;
    return (r) => r.city?.toLowerCase() === city && one(region, r);
  }
  return (r) => one(parts[0] ?? "", r);
}

/** Stable short hash for binding a cursor to its query (FNV-1a, 32-bit). */
export function fingerprint(value: unknown): string {
  const s = JSON.stringify(value);
  let h = 0x811c9dc5;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 0x01000193);
  }
  return (h >>> 0).toString(16).padStart(8, "0");
}

export type CursorCheck = { ok: true; offset: number } | { ok: false; reason: string };

export function encodeCursor(snapshotId: string, fp: string, offset: number): string {
  return `${snapshotId}:${fp}:${offset}`;
}

export function decodeCursor(cursor: string, snapshotId: string, fp: string): CursorCheck {
  const m = /^(.+):([0-9a-f]{8}):(\d{1,6})$/.exec(cursor);
  if (!m) return { ok: false, reason: "The cursor is malformed. Send next.arguments back unchanged." };
  if (m[1] !== snapshotId) return { ok: false, reason: "The cursor is from another snapshot. Start the search again." };
  if (m[2] !== fp) return { ok: false, reason: "The cursor belongs to a different query. Send next.arguments back unchanged." };
  return { ok: true, offset: Number(m[3]) };
}

/** Rejects lookups that look like personal data. Only public lookup terms belong in a query. */
export function looksPrivate(value: string): string | null {
  if (/[^\s@]+@[^\s@]+\.[^\s@]+/.test(value)) return "an email address";
  if (/(\+?\d[\d\s().-]{8,}\d)/.test(value)) return "a phone number or long digit string";
  if (/https?:\/\//i.test(value)) return "a URL";
  return null;
}
