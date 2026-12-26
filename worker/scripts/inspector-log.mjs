#!/usr/bin/env node
// Runs MCP Inspector in CLI mode against a running server and writes docs/pilot/inspector-log.md.
// Usage: npm run dev (in another terminal), then: npm run inspect [-- http://127.0.0.1:8787/mcp]
import { execFileSync } from "node:child_process";
import { writeFileSync } from "node:fs";
import { join } from "node:path";

const url = process.argv[2] ?? "http://127.0.0.1:8787/mcp";
const bin = join(import.meta.dirname, "../node_modules/.bin/mcp-inspector");
const out = join(import.meta.dirname, "../../docs/pilot/inspector-log.md");

function inspector(args) {
  const argv = ["--cli", url, "--transport", "http", ...args];
  let stdout;
  try {
    stdout = execFileSync(bin, argv, { encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
  } catch (err) {
    stdout = (err.stdout || "") + (err.stderr || "");
  }
  return { cmd: `mcp-inspector --cli ${url} --transport http ${args.map((a) => (/[\s"]/.test(a) ? `'${a}'` : a)).join(" ")}`, stdout };
}

function show(stdout) {
  // On isError the CLI prints the result, then a second {"error": ...} line; keep both, readably.
  const split = stdout.indexOf('\n{"error"');
  const trailer = split >= 0 ? "\n// inspector: " + stdout.slice(split + 1).trim() : "";
  if (split >= 0) stdout = stdout.slice(0, split);
  return showOne(stdout) + trailer;
}

function showOne(stdout) {
  try {
    const j = JSON.parse(stdout);
    if (j.structuredContent) return JSON.stringify({ isError: j.isError ?? false, structuredContent: j.structuredContent }, null, 2);
    if (j.tools) {
      return JSON.stringify(
        j.tools.map((t) => ({
          name: t.name,
          annotations: t.annotations,
          inputs: Object.fromEntries(Object.entries(t.inputSchema.properties ?? {}).map(([k, v]) => [k, v.type + (v.maxLength ? ` ≤${v.maxLength}` : "") + (v.enum ? ` ${v.enum.join("|")}` : "")])),
          required: t.inputSchema.required ?? [],
          additionalProperties: t.inputSchema.additionalProperties,
        })),
        null,
        2,
      );
    }
    return JSON.stringify(j, null, 2);
  } catch {
    return stdout.trim();
  }
}

const call = (tool, ...args) => ["--method", "tools/call", "--tool-name", tool, ...(args.length ? ["--tool-arg", ...args] : [])];
const steps = [
  ["tools/list", ["--method", "tools/list"]],
  ["describe_coverage", call("describe_coverage")],
  ["list_organization_facets", call("list_organization_facets")],
  ["discover_organizations: robot in Boston, page 1", call("discover_organizations", "query=robot", "location=Boston", "limit=3")],
];

const sections = [];
let nextCursor = null;
for (const [title, args] of steps) {
  const r = inspector(args);
  sections.push({ title, ...r });
  try {
    nextCursor = JSON.parse(r.stdout).structuredContent?.next_cursor ?? nextCursor;
  } catch {}
}
const more = [
  ["discover_organizations: page 2 with the returned cursor", call("discover_organizations", "query=robot", "location=Boston", "limit=3", `cursor=${nextCursor}`)],
  ["discover_organizations: a complete zero", call("discover_organizations", "query=zzqxv")],
  ["discover_organizations: zero with incomplete coverage", call("discover_organizations", "topic=Underwater acoustics")],
  ["discover_organizations: labs doing machine learning", call("discover_organizations", 'query="machine learning"', "organization_type=lab")],
  ["get_organization: a lab with a parent-institution route", call("get_organization", "organization_id=mit-csail")],
  ["get_organization: careers route researched, none found (unknown)", call("get_organization", "organization_id=axoft")],
  ["get_organization: not in this slice", call("get_organization", "organization_id=no-such-org")],
  ["error: cursor from a different query", call("discover_organizations", "query=AI", `cursor=${nextCursor}`)],
  ["error: personal data in a lookup", call("discover_organizations", "query=jane.doe@example.com")],
];
for (const [title, args] of more) sections.push({ title, ...inspector(args) });

const now = new Date().toISOString().slice(0, 10);
const md = [
  "# MCP Inspector log (CLI mode)",
  "",
  `Run on ${now} against the local Worker (\`wrangler dev\`, local D1 seeded from \`slice/seed.sql\`) at \`${url}\`, using \`@modelcontextprotocol/inspector\` installed in \`worker/\`. Regenerate with \`npm run inspect\` while \`npm run dev\` is running.`,
  "",
  "Tool calls show `structuredContent` only; the text content carries the same JSON. Undeclared arguments (such as `resume`) are rejected by the server's closed schemas; see `worker/test/release-gate.test.ts`, which sends them directly because the Inspector CLI types arguments by the declared schema.",
  "",
  ...sections.flatMap((s) => [`## ${s.title}`, "", "```sh", s.cmd, "```", "", "```json", show(s.stdout), "```", ""]),
].join("\n");
writeFileSync(out, md);
console.log(`wrote ${out} (${sections.length} calls)`);
