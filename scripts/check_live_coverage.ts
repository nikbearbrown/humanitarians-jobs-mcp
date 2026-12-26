// Compare what the live Jobs MCP serves with the pinned dataset and this pilot slice.
// Writes docs/pilot/live-coverage.md.
//
// Usage (Node 22.6+ runs TypeScript directly; Node 25 needs no flag):
//   python3 scripts/build_slice.py          # fetches the pinned dataset into .cache/ and builds slice/
//   node scripts/check_live_coverage.ts [--endpoint URL]
//
// Sends 1 + (slice size) sequential requests to the live endpoint, all public lookups by organization id.
import { readFileSync, readdirSync, writeFileSync, existsSync } from "node:fs";
import { join } from "node:path";

const ROOT = join(import.meta.dirname, "..");
const argEndpoint = process.argv.indexOf("--endpoint");
const ENDPOINT = argEndpoint > 0 ? process.argv[argEndpoint + 1] : "https://jobs-mcp-pilot.humanitarians-jobs-worker.workers.dev/mcp";
const DATASET = join(ROOT, ".cache/jobs-mcp-dataset/dataset");
const manifest = JSON.parse(readFileSync(join(ROOT, "slice/manifest.json"), "utf8"));

if (!existsSync(DATASET)) {
  console.error("Pinned dataset not found. Run: python3 scripts/build_slice.py");
  process.exit(1);
}

let rpcId = 0;
async function rpc(method: string, params: Record<string, unknown> = {}): Promise<any> {
  const res = await fetch(ENDPOINT, {
    method: "POST",
    headers: { "content-type": "application/json", accept: "application/json, text/event-stream", "mcp-protocol-version": "2025-06-18" },
    body: JSON.stringify({ jsonrpc: "2.0", id: ++rpcId, method, params }),
  });
  const text = await res.text();
  const data = text.startsWith("{") ? text : text.split("\n").filter((l) => l.startsWith("data: ")).map((l) => l.slice(6)).join("");
  const msg = JSON.parse(data);
  if (msg.error) throw new Error(`${method}: ${msg.error.message}`);
  return msg.result;
}
const tool = async (name: string, args: Record<string, unknown> = {}) => (await rpc("tools/call", { name, arguments: args })).structuredContent;

// ---------- dataset: organization field coverage across every accepted organization ----------
const orgRecords: any[] = [];
const orgRoot = join(DATASET, "records/organizations");
for (const type of readdirSync(orgRoot)) {
  for (const id of readdirSync(join(orgRoot, type))) {
    const p = join(orgRoot, type, id, "record.json");
    if (existsSync(p)) orgRecords.push(JSON.parse(readFileSync(p, "utf8")));
  }
}
const datasetPopulated: Record<string, number> = {};
const sliceIds = new Set<string>(manifest.organizations.map((o: { id: string }) => o.id));
const slicePopulated: Record<string, number> = {};
for (const r of orgRecords) {
  for (const [k, v] of Object.entries(r.value_status ?? {})) {
    datasetPopulated[k] ??= 0;
    if (v === "populated") datasetPopulated[k]++;
    if (sliceIds.has(r.organization_id)) {
      slicePopulated[k] ??= 0;
      if (v === "populated") slicePopulated[k]++;
    }
  }
}
// host_organization_id has no value_status entry; count it directly.
const host = (r: any) => r.subtype_details?.host_organization_id?.review_status === "source_checked";
datasetPopulated["subtype_details.host_organization_id"] = orgRecords.filter(host).length;
slicePopulated["subtype_details.host_organization_id"] = orgRecords.filter((r) => sliceIds.has(r.organization_id) && host(r)).length;

// Dataset field → key in a served record (live get_organization and this slice share these names).
const SERVED_AS: Record<string, string> = {
  display_name: "name",
  website_url: "website",
  description: "description",
  headquarters_area: "locations",
  office_areas: "locations",
  focus_areas: "focus",
  recruiting_routes: "careers",
  "subtype_details.host_organization_id": "part_of",
};

// ---------- live endpoint ----------
const coverage = await tool("describe_coverage");
const liveKeys = new Set<string>();
const parity: string[] = [];
let liveFound = 0;
for (const id of [...sliceIds].sort()) {
  const live = await tool("get_organization", { organization_id: id });
  const sliceRec = JSON.parse(
    readFileSync(join(ROOT, "slice/seed.sql"), "utf8")
      .split("\n")
      .find((l) => l.startsWith(`INSERT INTO organizations`) && l.includes(`VALUES ('${id}',`))!
      .replace(/^.*, '(\{.*\})'\);$/, "$1")
      .replace(/''/g, "'"),
  );
  if (live.status !== "ok" || !live.record) {
    parity.push(`| ${id} | not served live (${live.status}) | | |`);
    continue;
  }
  liveFound++;
  for (const [k, v] of Object.entries(live.record)) if (v !== null) liveKeys.add(k);
  const lr = live.record;
  const liveRoute = lr.careers?.[0];
  const sliceRoute = sliceRec.careers.routes[0];
  const sameDesc = (lr.description?.value ?? null) === (sliceRec.description.value ?? null);
  const sameUrl = (liveRoute?.url ?? null) === (sliceRoute?.url ?? null);
  const liveLabel = liveRoute ? `${liveRoute.kind} / ${liveRoute.whose} / ${liveRoute.link_check}` : "none";
  const sliceLabel = sliceRoute ? `${sliceRoute.route_status} (${sliceRoute.whose})` : sliceRec.careers.status;
  parity.push(`| ${id} | ${sameDesc ? "same" : "**differs**"} | ${sameUrl ? "same" : "**differs**"} | ${liveLabel} | ${sliceLabel} |`);
}

const NOT_SERVED_LIVE = new Set<string>(coverage.in_dataset_not_served?.organization_fields ?? []);
const rows = Object.keys(datasetPopulated)
  .sort()
  .map((field) => {
    const servedAs = SERVED_AS[field];
    const live = servedAs && liveKeys.has(servedAs);
    const category = live
      ? "served live"
      : datasetPopulated[field] > 0
        ? "in pinned dataset, not served"
        : "not researched";
    const note = NOT_SERVED_LIVE.has(field) ? " (listed by live describe_coverage)" : "";
    return `| \`${field}\` | ${live ? `yes, as \`${servedAs}\`` : "no"} | ${datasetPopulated[field]} | ${slicePopulated[field] ?? 0} | ${servedAs ? `\`${servedAs}\`` : "not served"} | ${category}${note} |`;
  });

const extraLive = [...liveKeys].filter((k) => !Object.values(SERVED_AS).includes(k) && !["id", "type", "record_source"].includes(k));

const md = `# Live coverage check

Generated ${new Date().toISOString().slice(0, 10)} by \`node scripts/check_live_coverage.ts\`. Compares the live endpoint (\`${ENDPOINT}\`, snapshot \`${coverage.snapshot_id}\`, dataset revision \`${String(coverage.snapshot?.dataset_revision).slice(0, 7)}\`) with the pinned dataset (\`${manifest.source.commit.slice(0, 7)}\`, ${orgRecords.length} organization records) and this branch's slice (\`${manifest.snapshot_id}\`, ${sliceIds.size} organizations).

Live serves ${coverage.served?.organizations} organizations; ${liveFound} of the ${sliceIds.size} slice organizations were found live.

## Organization fields

"Populated" counts records whose \`value_status\` is \`populated\`. Categories: **served live**: the live \`get_organization\` returns it; **in pinned dataset, not served**: at least one accepted record has a source-checked value, but live does not return it; **not researched**: no accepted organization record has a value yet.

| Dataset field | Live endpoint | Populated in dataset (of ${orgRecords.length}) | Populated in slice (of ${sliceIds.size}) | Pilot slice serves as | Category |
| --- | --- | ---: | ---: | --- | --- |
${rows.join("\n")}

Live also returns: ${extraLive.map((k) => `\`${k}\``).join(", ") || "nothing else"}. The pilot slice returns \`internship_program\` (always \`not_researched\`) and a \`not_served\` block marking each field below as \`not_served_by_endpoint\`.

## Never served (live \`describe_coverage\`)

${(coverage.not_served ?? []).map((x: string) => `- ${x}`).join("\n")}

Record types in the dataset but not served live: ${Object.entries(coverage.in_dataset_not_served?.record_types ?? {})
  .map(([k, v]) => `${k} (${v})`)
  .join(", ")}.

## Slice vs live, per organization

Same pinned revision, so descriptions and URLs should agree; route labels differ by design. Live splits a route into \`kind / whose / link_check\`; the slice adds the contract's single \`route_status\`, which is \`not_verified\` whenever the link check is not \`verified\`.

| Organization | Description | Careers URL | Live route label | Slice route status |
| --- | --- | --- | --- | --- |
${parity.join("\n")}
`;

writeFileSync(join(ROOT, "docs/pilot/live-coverage.md"), md);
console.log(`wrote docs/pilot/live-coverage.md (${rows.length} fields, ${liveFound}/${sliceIds.size} slice organizations found live)`);
