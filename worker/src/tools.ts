// The four read-only tools as plain functions over a Store. server.ts wraps them for MCP.
// Each returns { body, isError } where body.status is one of the response states listed in
// describe_coverage: ok, no_matches_in_snapshot, no_matches_coverage_incomplete, invalid_cursor,
// invalid_argument, rejected_private_data, not_in_snapshot, snapshot_mismatch, unavailable.

import {
  CAREERS_NOTE,
  decodeCursor,
  encodeCursor,
  fingerprint,
  locationMatcher,
  looksPrivate,
  PAGE_CAP,
  PAGE_DEFAULT,
  parseTerms,
  RANKING,
  termMatches,
  Unavailable,
  type Meta,
  type OrgRecord,
  type Row,
  type Store,
} from "./store";

export type ToolOutput = { body: Record<string, unknown> & { status: string }; isError?: boolean; count?: number };

const LIVE_ENDPOINT = "https://jobs-mcp-pilot.humanitarians-jobs-worker.workers.dev/mcp";

function unavailable(): ToolOutput {
  return {
    body: {
      status: "unavailable",
      message: "The pilot data store could not be read. This is not a zero-match result; try again later.",
    },
    isError: true,
  };
}

async function guarded(fn: () => Promise<ToolOutput>): Promise<ToolOutput> {
  try {
    return await fn();
  } catch (err) {
    if (err instanceof Unavailable) return unavailable();
    throw err;
  }
}

// ---------- describe_coverage ----------

export function describeCoverage(store: Store): Promise<ToolOutput> {
  return guarded(async () => {
    const m = await store.meta();
    return {
      body: {
        status: "ok",
        snapshot_id: m.snapshot.snapshot_id,
        snapshot: {
          scope: m.snapshot.scope,
          dataset: m.snapshot.source.dataset,
          dataset_revision: m.snapshot.source.commit,
          dataset_snapshot_date: m.snapshot.source.dataset_snapshot_date,
          manifest: "slice/manifest.json in github.com/nikbearbrown/humanitarians-jobs-mcp (branch pilot/real-data-advisor)",
          review_status: "pending human review",
        },
        about:
          "Organization leads from a small, pinned, source-checked slice. Not job openings, internships, co-ops or a live board. " +
          `The live pilot (${LIVE_ENDPOINT}) serves the wider 1,066-organization snapshot from the same dataset revision.`,
        served: m.counts,
        field_status: {
          verified: "Source-checked value with source_url and checked_at for each source.",
          unknown: "Researched in the dataset, but no verified value was found. Not the same as 'none'.",
          not_researched: "No research pass has covered this field yet. Not the same as 'none'.",
          not_served_by_endpoint: "May exist in the dataset or elsewhere, but this endpoint does not serve it.",
        },
        careers_route_status: {
          official_careers_page: "The organization's own careers page, link checked.",
          verified_board: "A supported job board for this organization, link checked.",
          shared_or_parent_route: "A route shared with or owned by a parent institution, link checked.",
          not_verified: "A recorded route whose link or ownership has not been checked.",
          note: CAREERS_NOTE,
        },
        response_status: {
          ok: "Results returned. Check coverage.complete: false means some organizations could not be evaluated for a filter.",
          no_matches_in_snapshot: "Every organization was evaluated and none matched.",
          no_matches_coverage_incomplete: "Nothing matched, but some organizations lack the data needed to evaluate a filter.",
          unavailable: "The data store could not be read. Not a zero-match result.",
          invalid_cursor: "The cursor is malformed, from another snapshot, or from a different query.",
          invalid_argument: "An argument value is not one this snapshot accepts.",
          rejected_private_data: "A lookup looked like personal data (email, phone number, URL). Send public terms only.",
          not_in_snapshot: "No organization with that id in this slice.",
          snapshot_mismatch: "The snapshot_id sent does not match this snapshot.",
        },
        in_dataset_not_served: {
          record_types: ["occupation", "role", "skill", "knowledge", "ability", "technology", "course", "certification", "degree"],
          organization_fields: ["legal_name", "legal_jurisdiction", "external_ids"],
        },
        not_served: [
          "current vacancies",
          "open internships or co-ops",
          "role details or role requirements",
          "occupation details",
          "sponsorship eligibility",
          "organization size",
          "pay",
        ],
        search: {
          tool: "discover_organizations",
          query: 'Words or "quoted phrases" matched in names, verified focus tags and source-checked descriptions. match: any (default) or all.',
          filters: {
            location: 'city, state/region or country code, e.g. "Boston" or "Cambridge, MA"',
            organization_type: m.facets.organization_types,
            topic: `exact verified focus tag (${m.facets.topics.join(", ") || "none"})`,
            name: "substring of the organization name",
          },
          labels: {
            verified_topic_tag: "Query word found in a source-checked focus tag.",
            name_match: "Query word found in the organization's name.",
            text_match: "Query word found in a source-checked description. A text match, not a verified topic tag.",
          },
          page: { default: PAGE_DEFAULT, cap: PAGE_CAP, cursor: "Send next.arguments back unchanged." },
          ranking: RANKING,
        },
        examples: [
          { tool: "discover_organizations", arguments: { query: "robot", location: "Boston" } },
          { tool: "discover_organizations", arguments: { query: '"machine learning"', organization_type: "lab" } },
          { tool: "get_organization", arguments: { organization_id: "mit-csail" } },
        ],
        note: CAREERS_NOTE,
      },
    };
  });
}

// ---------- list_organization_facets ----------

export function listFacets(store: Store): Promise<ToolOutput> {
  return guarded(async () => {
    const m = await store.meta();
    return {
      body: {
        status: "ok",
        snapshot_id: m.snapshot.snapshot_id,
        ...m.facets,
        coverage: {
          organizations: m.counts.organizations,
          by_type: m.counts.by_type,
          with_verified_focus_tag: m.counts.with_verified_focus_tag,
          with_verified_careers_route: m.counts.with_verified_careers_route,
          note: "Topics are verified focus tags only. Most organizations have no researched focus tag, so prefer query words.",
        },
      },
    };
  });
}

// ---------- discover_organizations ----------

export type DiscoverArgs = {
  query?: string;
  match?: "any" | "all";
  name?: string;
  location?: string;
  topic?: string;
  organization_type?: string;
  limit?: number;
  cursor?: string;
};

type TermHit = { term: string; in: "focus_tag" | "name" | "description"; label: string };
const BASIS_RANK = { focus_tag: 0, name: 1, description: 2 } as const;

export function discoverOrganizations(store: Store, args: DiscoverArgs): Promise<ToolOutput> {
  return guarded(async () => {
    const m = await store.meta();
    const snapshot_id = m.snapshot.snapshot_id;

    for (const key of ["query", "name", "location", "topic"] as const) {
      const v = args[key];
      const what = v ? looksPrivate(v) : null;
      if (what) {
        return {
          body: {
            status: "rejected_private_data",
            snapshot_id,
            message: `The ${key} looks like ${what}. Send only public lookup terms; keep personal details in your own workspace.`,
          },
          isError: true,
        };
      }
    }

    let types: string[] | null = null;
    if (args.organization_type) {
      types = [...new Set(args.organization_type.split(",").map((t) => t.trim().toLowerCase()).filter(Boolean))];
      const bad = types.filter((t) => !m.facets.organization_types.includes(t));
      if (bad.length) {
        return {
          body: {
            status: "invalid_argument",
            snapshot_id,
            message: `Unknown organization_type: ${bad.join(", ")}.`,
            valid_values: m.facets.organization_types,
          },
          isError: true,
        };
      }
    }

    const match = args.match ?? "any";
    const terms = args.query ? parseTerms(args.query) : [];
    const limit = Math.min(Math.max(args.limit ?? PAGE_DEFAULT, 1), PAGE_CAP);
    const applied: Record<string, unknown> = {};
    if (args.query) Object.assign(applied, { query: args.query, terms, match });
    for (const k of ["name", "location", "topic", "organization_type"] as const) if (args[k]) applied[k] = args[k];
    const fp = fingerprint(applied);

    let offset = 0;
    if (args.cursor) {
      const c = decodeCursor(args.cursor, snapshot_id, fp);
      if (!c.ok) {
        const { cursor: _drop, ...fresh } = args;
        return {
          body: { status: "invalid_cursor", snapshot_id, message: c.reason, next: { tool: "discover_organizations", arguments: fresh } },
          isError: true,
        };
      }
      offset = c.offset;
    }

    const rows = await store.rows(types);
    const atLocation = args.location ? locationMatcher(args.location) : null;
    const notEvaluated: Record<string, number> = {};
    const skip = (why: string) => (notEvaluated[why] = (notEvaluated[why] ?? 0) + 1);

    const hits: { row: Row; rec: OrgRecord; termHits: TermHit[]; matched: number; best: number }[] = [];
    for (const row of rows) {
      if (atLocation) {
        if (!row.city && !row.region && !row.country_code) { skip("no recorded location"); continue; }
        if (!atLocation(row)) continue;
      }
      const tags: string[] = row.focus_tags ? JSON.parse(row.focus_tags) : [];
      if (args.topic) {
        if (row.focus_status !== "verified") { skip("no researched focus tag"); continue; }
        if (!tags.some((t) => t.toLowerCase() === args.topic!.toLowerCase())) continue;
      }
      if (args.name && !row.name.toLowerCase().includes(args.name.toLowerCase())) continue;

      const termHits: TermHit[] = [];
      let matched = 0;
      for (const term of terms) {
        let hit: TermHit | null = null;
        if (tags.some((t) => termMatches(term, t))) hit = { term, in: "focus_tag", label: "verified_topic_tag" };
        else if (termMatches(term, row.name)) hit = { term, in: "name", label: "name_match" };
        else if (termMatches(term, row.description)) hit = { term, in: "description", label: "text_match" };
        if (hit) { termHits.push(hit); matched++; }
      }
      if (terms.length) {
        if (!row.description) skip("no source-checked description (matched by name or tags only)");
        if (match === "all" ? matched < terms.length : matched === 0) continue;
      }
      const best = termHits.length ? Math.min(...termHits.map((h) => BASIS_RANK[h.in])) : 3;
      hits.push({ row, rec: JSON.parse(row.record_json) as OrgRecord, termHits, matched, best });
    }

    hits.sort((a, b) => b.matched - a.matched || a.best - b.best || a.row.id.localeCompare(b.row.id));
    const total = hits.length;
    const incomplete = Object.values(notEvaluated).reduce((a, b) => a + b, 0) > 0;
    const coverage = incomplete
      ? { complete: false, not_evaluated: notEvaluated, note: "These organizations could not be checked against a filter; they are neither matches nor non-matches." }
      : { complete: true };

    if (total === 0) {
      return {
        body: {
          status: incomplete ? "no_matches_coverage_incomplete" : "no_matches_in_snapshot",
          snapshot_id,
          message: incomplete
            ? "No matches among the organizations that could be evaluated; some lack the data this filter needs."
            : "No matches in this snapshot. Every organization was evaluated.",
          applied,
          total: 0,
          results: [],
          coverage,
          suggestion: { tool: "describe_coverage", arguments: {}, why: "see what this snapshot can search, with example queries." },
          notes: [CAREERS_NOTE],
        },
        count: 0,
      };
    }

    const page = hits.slice(offset, offset + limit);
    const nextOffset = offset + page.length;
    const next_cursor = nextOffset < total ? encodeCursor(snapshot_id, fp, nextOffset) : null;
    const results = page.map(({ rec, termHits }) => summary(rec, termHits));
    return {
      body: {
        status: "ok",
        snapshot_id,
        applied,
        total,
        page: { from: page.length ? offset + 1 : 0, to: nextOffset, size: limit, cap: PAGE_CAP },
        results,
        coverage,
        next_cursor,
        next: next_cursor ? { tool: "discover_organizations", arguments: { ...args, cursor: next_cursor } } : null,
        ranking: RANKING,
        notes: [CAREERS_NOTE, "Results are leads from a fixed snapshot, not a ranking of employers."],
      },
      count: results.length,
    };
  });
}

function summary(rec: OrgRecord, termHits: TermHit[]) {
  const loc = rec.locations.value?.[0];
  let evidence = rec.description.sources?.[0] ?? null;
  const first = termHits[0];
  if (first?.in === "focus_tag") evidence = rec.focus.sources?.[0] ?? evidence;
  if (first?.in === "name") evidence = rec.name.sources?.[0] ?? evidence;
  const route = rec.careers.routes[0];
  return {
    id: rec.id,
    name: rec.name.value,
    type: rec.type,
    location: loc ? [loc.city, loc.region, loc.country_code].filter(Boolean).join(", ") : null,
    match: {
      basis: termHits.length ? "terms" : "filters",
      terms: termHits,
      ...(first?.in === "focus_tag" ? { tag: rec.focus.value?.find((t) => termMatches(first.term, t)) } : {}),
      ...(first?.in === "description" ? { excerpt: rec.description.value } : {}),
      evidence,
    },
    careers: route
      ? {
          route_status: route.route_status,
          url: route.url,
          whose: route.whose,
          link_check: route.link_check,
          link_checked_at: route.link_checked_at,
          note: route.note,
        }
      : { route_status: null, status: rec.careers.status, url: null, note: "No careers route recorded in this snapshot." },
    details: { tool: "get_organization", arguments: { organization_id: rec.id } },
  };
}

// ---------- get_organization ----------

export function getOrganization(store: Store, args: { organization_id: string; snapshot_id?: string }): Promise<ToolOutput> {
  return guarded(async () => {
    const m = await store.meta();
    const snapshot_id = m.snapshot.snapshot_id;
    if (args.snapshot_id && args.snapshot_id !== snapshot_id) {
      return {
        body: { status: "snapshot_mismatch", snapshot_id, message: `This endpoint serves ${snapshot_id}, not ${args.snapshot_id}. Search again.` },
        isError: true,
      };
    }
    const rec = await store.organization(args.organization_id);
    if (!rec) {
      return {
        body: {
          status: "not_in_snapshot",
          snapshot_id,
          record: null,
          message: `No organization "${args.organization_id}" in this pilot slice. The live pilot covers more organizations.`,
        },
        count: 0,
      };
    }
    return {
      body: { status: "ok", snapshot_id, record: rec, vacancy_status: "not_served", careers_note: `No live job posting check was performed. ${CAREERS_NOTE}` },
      count: 1,
    };
  });
}

export type { Meta };
