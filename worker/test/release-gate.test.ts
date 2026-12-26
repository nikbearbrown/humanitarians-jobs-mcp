// Release gate from docs/build-plan.md step 3, run against the real pinned slice (slice/seed.sql)
// through a real MCP client. Fixtures are added only where the slice cannot exercise a case.
import { afterEach, beforeAll, describe, expect, it, vi } from "vitest";
import { connect, fixtureOrg, MANIFEST, sliceDb } from "./helpers";

type Conn = Awaited<ReturnType<typeof connect>>;
let s: Conn;

beforeAll(async () => {
  s = await connect(sliceDb());
});

afterEach(() => vi.restoreAllMocks());

const allRecords = async (conn: Conn) => {
  const ids: string[] = [];
  let args: Record<string, unknown> = { limit: 25 };
  for (;;) {
    const b = await conn.body("discover_organizations", args);
    ids.push(...b.results.map((r: { id: string }) => r.id));
    if (!b.next) break;
    args = b.next.arguments;
  }
  return Promise.all(ids.map(async (id) => (await conn.body("get_organization", { organization_id: id })).record));
};

describe("1. lab type present", () => {
  it("lists lab as a facet and returns labs in their own right, linked to the parent", async () => {
    const facets = await s.body("list_organization_facets");
    expect(facets.organization_types).toContain("lab");
    const labs = await s.body("discover_organizations", { organization_type: "lab", limit: 25 });
    expect(labs.total).toBe(MANIFEST.counts.by_type.lab);
    expect(labs.results.every((r: { type: string }) => r.type === "lab")).toBe(true);
    const csail = (await s.body("get_organization", { organization_id: "mit-csail" })).record;
    expect(csail.type).toBe("lab");
    expect(csail.part_of).toMatchObject({ status: "verified", value: { id: "mit", name: "Massachusetts Institute of Technology" } });
  });
});

describe("2. a shared domain does not merge organizations", () => {
  it("keeps slice organizations on the same parent domain as separate records", async () => {
    const records = await allRecords(s);
    expect(records).toHaveLength(MANIFEST.counts.organizations);
    expect(new Set(records.map((r) => r.id)).size).toBe(records.length);
    const byDomain = new Map<string, string[]>();
    for (const r of records) {
      const domain = new URL(r.website.value).hostname.split(".").slice(-2).join(".");
      byDomain.set(domain, [...(byDomain.get(domain) ?? []), r.id]);
    }
    const mit = byDomain.get("mit.edu") ?? [];
    expect(mit.length).toBeGreaterThan(1); // CSAIL, MIT-IBM lab and ORC share mit.edu
    expect(new Set(mit).size).toBe(mit.length);
  });

  it("keeps two organizations with the same website and careers URL distinct", async () => {
    const shared = { website: "https://shared.example.edu/", careersUrl: "https://shared.example.edu/jobs" };
    const conn = await connect(
      sliceDb(fixtureOrg({ id: "fixture-lab-a", name: "Fixture Lab A", ...shared }) + fixtureOrg({ id: "fixture-lab-b", name: "Fixture Lab B", ...shared })),
    );
    const b = await conn.body("discover_organizations", { name: "Fixture Lab" });
    expect(b.results.map((r: { id: string }) => r.id)).toEqual(["fixture-lab-a", "fixture-lab-b"]);
    expect((await conn.body("get_organization", { organization_id: "fixture-lab-a" })).record.name.value).toBe("Fixture Lab A");
    expect((await conn.body("get_organization", { organization_id: "fixture-lab-b" })).record.name.value).toBe("Fixture Lab B");
  });
});

describe("3. parent and shared routes are labeled", () => {
  it("labels a lab's route through its parent institution", async () => {
    const route = (await s.body("get_organization", { organization_id: "mit-csail" })).record.careers.routes[0];
    expect(route).toMatchObject({ route_status: "shared_or_parent_route", whose: "parent_institution", link_check: "verified" });
    expect(route.note).toMatch(/not evidence of an opening/);
  });

  it("does not present an unverified shared board as the organization's own page", async () => {
    const route = (await s.body("get_organization", { organization_id: "massrobotics" })).record.careers.routes[0];
    expect(route).toMatchObject({ route_status: "not_verified", kind: "shared_or_parent_route", whose: "not_established", link_check: "not_checked" });
    expect(route.scope).toMatch(/not MassRobotics/);
  });

  it("uses only the four contract route statuses and always carries the careers note", async () => {
    for (const r of await allRecords(s)) {
      for (const route of r.careers.routes) {
        expect(["official_careers_page", "verified_board", "shared_or_parent_route", "not_verified"]).toContain(route.route_status);
        expect(route.note).toBe("A place to look, not evidence of an opening.");
      }
    }
  });
});

describe("4. missing and empty coverage differ", () => {
  it("separates a complete zero, an incomplete zero and results with incomplete coverage", async () => {
    const none = await s.body("discover_organizations", { query: "zzqxv" });
    expect(none).toMatchObject({ status: "no_matches_in_snapshot", total: 0, coverage: { complete: true } });

    const unevaluable = await s.body("discover_organizations", { topic: "Underwater acoustics" });
    expect(unevaluable.status).toBe("no_matches_coverage_incomplete");
    expect(unevaluable.coverage.complete).toBe(false);
    expect(unevaluable.coverage.not_evaluated["no researched focus tag"]).toBe(
      MANIFEST.counts.organizations - MANIFEST.counts.with_verified_focus_tag,
    );

    const partial = await s.body("discover_organizations", { topic: "Robotics" });
    expect(partial.status).toBe("ok");
    expect(partial.results.map((r: { id: string }) => r.id)).toEqual(["massrobotics"]);
    expect(partial.coverage.complete).toBe(false);
  });

  it("answers unavailable, not zero matches, when the data store is missing", async () => {
    const down = await connect(undefined);
    const r = await down.call("discover_organizations", { query: "robot" });
    expect(r.isError).toBe(true);
    expect(r.structuredContent.status).toBe("unavailable");
    expect(r.structuredContent).not.toHaveProperty("total");
  });

  it("keeps unknown, not_researched and not_served_by_endpoint distinct in a record", async () => {
    const axoft = (await s.body("get_organization", { organization_id: "axoft" })).record;
    expect(axoft.careers).toEqual({ status: "unknown", routes: [] });
    const hantel = (await s.body("get_organization", { organization_id: "dana-farber-cancer-institute-andrew-hantel-lab" })).record;
    expect(hantel.careers).toEqual({ status: "not_researched", routes: [] });
    expect(hantel.focus).toEqual({ status: "not_researched", value: null });
    expect(hantel.not_served.current_openings.status).toBe("not_served_by_endpoint");
    expect(hantel.not_served.role_requirements.note).toMatch(/not a role requirement/);
  });
});

describe("5. unknown and private arguments are rejected", () => {
  it("rejects keys the schema does not declare", async () => {
    for (const [tool, args] of [
      ["discover_organizations", { query: "robot", resume: "my CV" }],
      ["discover_organizations", { query: "robot", email: "a@b.co" }],
      ["get_organization", { organization_id: "mit-csail", profile: {} }],
      ["describe_coverage", { anything: 1 }],
    ] as const) {
      const r = await s.call(tool, args as Record<string, unknown>);
      expect(r.isError).toBe(true);
      expect(r.content[0].text).toMatch(/Input validation error/);
    }
  });

  it("rejects personal data in public lookup fields without echoing it", async () => {
    for (const query of ["jane.doe@example.com robotics", "call me at +1 617 555 0100", "https://linkedin.com/in/someone"]) {
      const r = await s.call("discover_organizations", { query });
      expect(r.isError).toBe(true);
      expect(r.structuredContent.status).toBe("rejected_private_data");
      expect(JSON.stringify(r.structuredContent)).not.toContain(query);
    }
  });

  it("rejects malformed ids, oversized input and unknown types", async () => {
    expect((await s.call("get_organization", { organization_id: "../etc/passwd" })).isError).toBe(true);
    expect((await s.call("discover_organizations", { query: "x".repeat(121) })).isError).toBe(true);
    expect((await s.call("discover_organizations", { limit: 26 })).isError).toBe(true);
    const bad = await s.call("discover_organizations", { organization_type: "startup" });
    expect(bad.structuredContent).toMatchObject({ status: "invalid_argument" });
  });
});

describe("6. arguments are never logged", () => {
  it("logs tool, status and counts without any argument value", async () => {
    const lines: string[] = [];
    for (const level of ["log", "info", "warn", "error", "debug"] as const) {
      vi.spyOn(console, level).mockImplementation((...a: unknown[]) => void lines.push(a.map(String).join(" ")));
    }
    const marker = "canarytermxyz";
    await s.call("discover_organizations", { query: `robot ${marker}`, location: `Boston${marker}`, name: marker });
    await s.call("discover_organizations", { query: `${marker}@example.com` });
    await s.call("get_organization", { organization_id: `${marker}-org` });
    await s.call("discover_organizations", { query: "robot", cursor: `${marker}:00000000:5` });

    expect(lines.length).toBeGreaterThanOrEqual(4);
    expect(lines.join("\n")).not.toContain(marker);
    const parsed = lines.map((l) => JSON.parse(l));
    expect(parsed.map((p) => p.tool)).toEqual(["discover_organizations", "discover_organizations", "get_organization", "discover_organizations"]);
    for (const p of parsed) expect(Object.keys(p).sort()).toEqual(expect.arrayContaining(["event", "tool", "status", "duration_ms"]));
  });
});

describe("7. mismatched cursors are rejected", () => {
  it("pages with its own cursor and rejects one from another query, snapshot or format", async () => {
    const first = await s.body("discover_organizations", { query: "robot", limit: 3 });
    expect(first.next_cursor).toBeTruthy();
    const second = await s.body("discover_organizations", first.next.arguments);
    expect(second.status).toBe("ok");
    expect(second.page.from).toBe(4);
    const ids1 = first.results.map((r: { id: string }) => r.id);
    expect(second.results.some((r: { id: string }) => ids1.includes(r.id))).toBe(false);

    const otherQuery = await s.call("discover_organizations", { query: "AI", cursor: first.next_cursor });
    expect(otherQuery.structuredContent).toMatchObject({ status: "invalid_cursor" });
    expect(otherQuery.structuredContent.message).toMatch(/different query/);

    const otherSnapshot = first.next_cursor.replace(MANIFEST.snapshot_id, "jobs-mcp-pilot-2026-12-20-v4");
    const r2 = await s.call("discover_organizations", { query: "robot", cursor: otherSnapshot });
    expect(r2.structuredContent.message).toMatch(/another snapshot/);

    const r3 = await s.call("discover_organizations", { query: "robot", cursor: "bogus" });
    expect(r3.structuredContent.message).toMatch(/malformed/);
  });

  it("rejects a get_organization snapshot_id from another snapshot", async () => {
    const r = await s.call("get_organization", { organization_id: "mit-csail", snapshot_id: "jobs-mcp-pilot-2026-12-20-v4" });
    expect(r.structuredContent.status).toBe("snapshot_mismatch");
  });
});

describe("8. exact sources and checked dates are returned", () => {
  // Expected values are the dataset's sources.json entries at 088f51f, which the live endpoint also serves.
  it("returns the dataset's source URL and checked date for each field", async () => {
    const bd = (await s.body("get_organization", { organization_id: "boston-dynamics" })).record;
    expect(bd.description.sources).toEqual([{ source_url: "https://bostondynamics.com/about/", checked_at: "2026-12-12" }]);
    expect(bd.locations.value[0]).toEqual({
      city: "Waltham", region: "Massachusetts", country_code: "US",
      sources: [{ source_url: "https://bostondynamics.com/faq/", checked_at: "2026-12-12" }],
    });
    expect(bd.careers.routes[0]).toMatchObject({
      url: "https://bostondynamics.com/careers/",
      route_status: "not_verified",
      sources: [{ source_url: "https://bostondynamics.com/careers/", checked_at: "2026-12-12" }],
    });
    const csail = (await s.body("get_organization", { organization_id: "mit-csail" })).record;
    expect(csail.locations.value[0].sources).toEqual([{ source_url: "https://www.csail.mit.edu/", checked_at: "2026-12-18" }]);
    expect(csail.careers.routes[0].link_checked_at).toBe("2026-12-15");
  });

  it("gives every verified field at least one source with a URL and an ISO date", async () => {
    for (const r of await allRecords(s)) {
      for (const key of ["name", "website", "description", "focus", "part_of"]) {
        const f = r[key];
        if (f.status !== "verified") continue;
        expect(f.sources.length).toBeGreaterThan(0);
        for (const src of f.sources) {
          expect(src.source_url).toMatch(/^https:\/\//);
          expect(src.checked_at).toMatch(/^\d{4}-\d{2}-\d{2}$/);
        }
      }
    }
  });

  it("serves only allowlisted fields and no occupation or role data", async () => {
    for (const r of await allRecords(s)) {
      expect(Object.keys(r)).toEqual(MANIFEST.allowlisted_fields);
      const text = JSON.stringify(r);
      expect(text).not.toMatch(/"(requirements|qualifications|occupation_code|soc_code|onet)"/);
    }
  });
});
