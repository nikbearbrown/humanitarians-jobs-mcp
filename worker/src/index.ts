// Cloudflare Worker entry point. Stateless Streamable HTTP MCP at /mcp; /health does a real D1 read.
// /mcp requests pass the checks in guard.ts first: method allow-list, rate limit, body size cap.

import { WebStandardStreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/webStandardStreamableHttp.js";
import { checkMethod, checkRateLimit, limitBody, type Env } from "./guard";
import { createServer, SERVER_NAME, SERVER_VERSION } from "./server";
import { Store, Unavailable } from "./store";

const CORS_HEADERS: Record<string, string> = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, POST, DELETE, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type, Accept, Authorization, Mcp-Session-Id, Mcp-Protocol-Version, Last-Event-ID",
  "Access-Control-Expose-Headers": "Mcp-Session-Id, Mcp-Protocol-Version",
};

function withCors(res: Response): Response {
  const out = new Response(res.body, res);
  for (const [k, v] of Object.entries(CORS_HEADERS)) out.headers.set(k, v);
  return out;
}

async function health(env: Env): Promise<Response> {
  try {
    const meta = await new Store(env.DB).meta();
    return Response.json({
      name: SERVER_NAME,
      version: SERVER_VERSION,
      status: "ok",
      snapshot_id: meta.snapshot.snapshot_id,
      organizations: meta.counts.organizations,
      mcp_endpoint: "/mcp",
    });
  } catch (err) {
    if (!(err instanceof Unavailable)) throw err;
    return Response.json({ name: SERVER_NAME, status: "unavailable", message: "The data store could not be read." }, { status: 503 });
  }
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const { pathname } = new URL(request.url);

    if (pathname === "/mcp") {
      const badMethod = checkMethod(request);
      if (badMethod) return withCors(badMethod);
    }

    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: CORS_HEADERS });
    }

    if (pathname === "/mcp") {
      const limited = await checkRateLimit(request, env);
      if (limited) return withCors(limited);

      const limitedBody = await limitBody(request);
      if (limitedBody instanceof Response) return withCors(limitedBody);

      const server = createServer(new Store(env.DB));
      const transport = new WebStandardStreamableHTTPServerTransport({
        sessionIdGenerator: undefined, // stateless
        enableJsonResponse: true,
      });
      await server.connect(transport);
      return withCors(await transport.handleRequest(limitedBody));
    }

    if (pathname === "/" || pathname === "/health") return withCors(await health(env));

    return withCors(new Response("Not found", { status: 404 }));
  },
} satisfies ExportedHandler<Env>;
