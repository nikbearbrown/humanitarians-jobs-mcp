// MCP server: four read-only tools over the pinned slice. Inputs are closed (unknown keys are
// rejected) and bounded. Logs record the tool, outcome, count, duration and snapshot, never arguments.

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { CfWorkerJsonSchemaValidator } from "@modelcontextprotocol/sdk/validation/cfworker";
import { z } from "zod";
import { PAGE_CAP, type Store } from "./store";
import { describeCoverage, discoverOrganizations, getOrganization, listFacets, type ToolOutput } from "./tools";

export const SERVER_NAME = "humanitarians-jobs-pilot-slice";
export const SERVER_VERSION = "0.3.0";

const READ_ONLY = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false } as const;

/** One structured line per tool call. Deliberately has no field for arguments or request bodies. */
export function logToolCall(entry: { tool: string; status: string; count?: number; duration_ms: number; snapshot_id?: string }): void {
  console.log(JSON.stringify({ event: "tool_call", ...entry }));
}

function respond(out: ToolOutput) {
  return {
    content: [{ type: "text" as const, text: JSON.stringify(out.body) }],
    structuredContent: out.body,
    ...(out.isError ? { isError: true } : {}),
  };
}

async function run(tool: string, fn: () => Promise<ToolOutput>) {
  const started = Date.now();
  let out: ToolOutput;
  try {
    out = await fn();
  } catch (err) {
    console.error(JSON.stringify({ event: "tool_error", tool, error: err instanceof Error ? err.name : "unknown" }));
    out = { body: { status: "unavailable", message: "Internal error. This is not a zero-match result." }, isError: true };
  }
  logToolCall({
    tool,
    status: out.body.status,
    count: out.count,
    duration_ms: Date.now() - started,
    snapshot_id: typeof out.body.snapshot_id === "string" ? out.body.snapshot_id : undefined,
  });
  return respond(out);
}

const text = (max: number, description: string) => z.string().trim().min(1).max(max).describe(description);

export function createServer(store: Store): McpServer {
  const server = new McpServer(
    { name: SERVER_NAME, version: SERVER_VERSION },
    {
      jsonSchemaValidator: new CfWorkerJsonSchemaValidator(), // Ajv compiles with eval, which Workers block
      instructions:
        "Read-only organization discovery over a small, pinned, source-checked slice (Greater Boston robotics and applied AI). " +
        "Call describe_coverage first. Send only public lookup terms, never résumé or personal details. " +
        "Results are leads, not openings: a careers page is a place to look, not evidence of an opening. " +
        "Report fields marked unknown, not_researched or not_served_by_endpoint as such.",
    },
  );

  server.registerTool(
    "describe_coverage",
    {
      title: "Describe coverage",
      description:
        "Call first. Snapshot and dataset revision, what is served versus only in the dataset or not served at all, status vocabularies, filters, page limits and example calls. Never returns records.",
      inputSchema: z.strictObject({}),
      annotations: READ_ONLY,
    },
    async () => run("describe_coverage", () => describeCoverage(store)),
  );

  server.registerTool(
    "list_organization_facets",
    {
      title: "List organization facets",
      description: "Every organization type, city and verified focus tag in this snapshot, with coverage counts.",
      inputSchema: z.strictObject({}),
      annotations: READ_ONLY,
    },
    async () => run("list_organization_facets", () => listFacets(store)),
  );

  server.registerTool(
    "discover_organizations",
    {
      title: "Discover organizations",
      description:
        "Find organization leads, not job openings. Send only public lookup terms. query matches words or \"quoted phrases\" in names, verified focus tags and source-checked descriptions; " +
        "each result says how it matched (verified_topic_tag, name_match or text_match) with an evidence link and checked date, plus its careers route status. " +
        "status distinguishes ok, no_matches_in_snapshot, no_matches_coverage_incomplete and unavailable. Send next.arguments for more.",
      inputSchema: z.strictObject({
        query: text(120, 'Public topic words, e.g. robot, "machine learning"').optional(),
        match: z.enum(["any", "all"]).describe("any (default): at least one term; all: every term").optional(),
        name: text(80, "Substring of the organization name").optional(),
        location: text(80, 'City, state/region or country code, e.g. Boston or "Cambridge, MA"').optional(),
        topic: text(80, "Exact verified focus tag (see list_organization_facets)").optional(),
        organization_type: text(80, "One type or a comma-separated list, e.g. lab, nonprofit").optional(),
        limit: z.number().int().min(1).max(PAGE_CAP).describe(`Page size, 1-${PAGE_CAP}; default 5`).optional(),
        cursor: z.string().max(180).describe("next_cursor from the previous page, unchanged").optional(),
      }),
      annotations: READ_ONLY,
    },
    async (args) => run("discover_organizations", () => discoverOrganizations(store, args)),
  );

  server.registerTool(
    "get_organization",
    {
      title: "Get organization",
      description:
        "Every served field for one organization, each with a status (verified with source_url and checked_at, unknown, not_researched or not_served_by_endpoint): " +
        "name, website, description, locations, focus, parent institution, careers routes (route status, whose page, link check) and internship-program signal. Never live vacancies.",
      inputSchema: z.strictObject({
        organization_id: z.string().regex(/^[a-z0-9][a-z0-9-]{0,90}$/).describe("id from discover_organizations"),
        snapshot_id: z.string().max(120).describe("Optional snapshot_id from discovery; a mismatch is reported").optional(),
      }),
      annotations: READ_ONLY,
    },
    async (args) => run("get_organization", () => getOrganization(store, args)),
  );

  return server;
}
