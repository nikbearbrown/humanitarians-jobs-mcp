// Test helpers: a node:sqlite database shaped like D1, loaded from the real slice/seed.sql,
// and an MCP client connected to the server over an in-memory transport.
import { readFileSync } from "node:fs";
import { DatabaseSync } from "node:sqlite";
import { join } from "node:path";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { InMemoryTransport } from "@modelcontextprotocol/sdk/inMemory.js";
import { createServer } from "../src/server";
import { Store, type SqlDb, type SqlStatement } from "../src/store";

export const SEED_PATH = join(import.meta.dirname, "../../slice/seed.sql");
export const MANIFEST = JSON.parse(readFileSync(join(import.meta.dirname, "../../slice/manifest.json"), "utf8"));

class Stmt implements SqlStatement {
  constructor(private db: DatabaseSync, private sql: string, private values: unknown[] = []) {}
  bind(...values: unknown[]): SqlStatement {
    return new Stmt(this.db, this.sql, values);
  }
  async all<T>(): Promise<{ results: T[] }> {
    return { results: this.db.prepare(this.sql).all(...(this.values as never[])) as T[] };
  }
  async first<T>(): Promise<T | null> {
    return (this.db.prepare(this.sql).get(...(this.values as never[])) as T | undefined) ?? null;
  }
}

/** The pinned slice in an in-memory database, optionally with extra SQL (fixtures) applied after it. */
export function sliceDb(extraSql = ""): SqlDb & { raw: DatabaseSync } {
  const db = new DatabaseSync(":memory:");
  db.exec(readFileSync(SEED_PATH, "utf8"));
  if (extraSql) db.exec(extraSql);
  return { raw: db, prepare: (sql: string) => new Stmt(db, sql) };
}

export type ToolResult = { isError?: boolean; content: { type: string; text: string }[]; structuredContent?: any };

export async function connect(db: SqlDb | undefined) {
  const [clientSide, serverSide] = InMemoryTransport.createLinkedPair();
  await createServer(new Store(db)).connect(serverSide);
  const client = new Client({ name: "release-gate-test", version: "0.0.0" });
  await client.connect(clientSide);
  const call = async (name: string, args: Record<string, unknown> = {}): Promise<ToolResult> =>
    (await client.callTool({ name, arguments: args })) as ToolResult;
  /** Structured body of a successful (non-validation-error) call. */
  const body = async (name: string, args: Record<string, unknown> = {}) => {
    const r = await call(name, args);
    if (!r.structuredContent) throw new Error(`no structured content: ${r.content[0]?.text}`);
    return r.structuredContent;
  };
  return { client, call, body };
}

/** Builds an INSERT for a fixture organization using the same record shape as build_slice.py. */
export function fixtureOrg(o: { id: string; name: string; website: string; careersUrl: string; city?: string }): string {
  const src = (url: string) => [{ source_url: url, checked_at: "2026-12-18" }];
  const record = {
    id: o.id,
    type: "lab",
    record_source: "fixture",
    name: { status: "verified", value: o.name, sources: src(o.website) },
    website: { status: "verified", value: o.website, sources: src(o.website) },
    description: { status: "verified", value: "A fixture lab studying robot perception.", sources: src(o.website), label: "source_checked_description" },
    locations: { status: "verified", value: [{ city: o.city ?? "Boston", region: "Massachusetts", country_code: "US", sources: src(o.website) }] },
    focus: { status: "not_researched", value: null },
    part_of: { status: "not_researched", value: null },
    careers: {
      status: "verified",
      routes: [
        {
          url: o.careersUrl, route_status: "shared_or_parent_route", kind: "shared_or_parent_route", whose: "parent_institution",
          link_check: "verified", link_checked_at: "2026-12-18", scope: "fixture", sources: src(o.careersUrl),
          note: "A place to look, not evidence of an opening.",
        },
      ],
    },
    internship_program: { status: "not_researched", note: "fixture" },
    not_served: {},
  };
  const q = (v: string) => `'${v.replace(/'/g, "''")}'`;
  return `INSERT INTO organizations (id, type, name, city, region, country_code, description, focus_tags, focus_status, record_json) VALUES (${q(o.id)}, 'lab', ${q(o.name)}, ${q(o.city ?? "Boston")}, 'Massachusetts', 'US', ${q(record.description.value)}, NULL, 'not_researched', ${q(JSON.stringify(record))});`;
}
