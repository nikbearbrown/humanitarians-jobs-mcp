// Request hygiene and rate limiting, exercised through the Worker's fetch handler.
import { describe, expect, it, vi } from "vitest";
import worker from "../src/index";
import { MAX_BODY_BYTES, type Env } from "../src/guard";
import { sliceDb } from "./helpers";

const MCP = "https://example.test/mcp";
const toolsList = JSON.stringify({ jsonrpc: "2.0", id: 1, method: "tools/list", params: {} });

function post(body: BodyInit, headers: Record<string, string> = {}): Request {
  return new Request(MCP, {
    method: "POST",
    headers: { "Content-Type": "application/json", Accept: "application/json, text/event-stream", ...headers },
    body,
  });
}

// Response.json() is typed as unknown in Workers types.
const json = async (res: Response): Promise<any> => res.json();

/** A fake binding that allows `allow` calls, then refuses; records the keys it saw. */
function fakeLimiter(allow: number) {
  const keys: string[] = [];
  const limiter: RateLimit = {
    limit: vi.fn(async ({ key }: RateLimitOptions) => {
      keys.push(key);
      return { success: keys.length <= allow };
    }),
  };
  return { limiter, keys };
}

describe("methods", () => {
  it("returns 405 with an Allow header for other methods on /mcp", async () => {
    for (const method of ["PUT", "PATCH"]) {
      const res = await worker.fetch(new Request(MCP, { method, body: "{}" }), {});
      expect(res.status).toBe(405);
      expect(res.headers.get("Allow")).toBe("GET, POST, DELETE, OPTIONS");
      expect((await json(res)).error).toBe("method_not_allowed");
    }
  });

  it("still answers OPTIONS preflight", async () => {
    const res = await worker.fetch(new Request(MCP, { method: "OPTIONS" }), {});
    expect(res.status).toBe(204);
  });
});

describe("body size", () => {
  it("serves a normal request", async () => {
    const res = await worker.fetch(post(toolsList), {});
    expect(res.status).toBe(200);
    const body = await json(res);
    expect(body.result.tools.map((t: { name: string }) => t.name)).toEqual([
      "describe_coverage",
      "list_organization_facets",
      "discover_organizations",
      "get_organization",
    ]);
  });

  it("rejects a body over 64 KB with 413", async () => {
    const res = await worker.fetch(post("x".repeat(MAX_BODY_BYTES + 1)), {});
    expect(res.status).toBe(413);
    expect((await json(res)).error).toBe("payload_too_large");
  });

  it("rejects a declared Content-Length over 64 KB without reading the body", async () => {
    const res = await worker.fetch(post("{}", { "Content-Length": String(MAX_BODY_BYTES + 1) }), {});
    expect(res.status).toBe(413);
  });

  it("counts streamed bytes when there is no Content-Length", async () => {
    const chunk = new Uint8Array(16 * 1024).fill(32);
    const stream = new ReadableStream<Uint8Array>({
      start(c) {
        for (let i = 0; i < 5; i++) c.enqueue(chunk); // 80 KB
        c.close();
      },
    });
    const req = new Request(MCP, { method: "POST", body: stream, duplex: "half" } as RequestInit);
    const res = await worker.fetch(req, {});
    expect(res.status).toBe(413);
  });
});

describe("rate limiting", () => {
  it("lets requests through when the binding is missing", async () => {
    for (let i = 0; i < 3; i++) {
      expect((await worker.fetch(post(toolsList), {})).status).toBe(200);
    }
  });

  it("returns 429 with Retry-After once the limit is hit, keyed by CF-Connecting-IP", async () => {
    const { limiter, keys } = fakeLimiter(2);
    const env: Env = { MCP_RATE_LIMITER: limiter };
    const ip = { "CF-Connecting-IP": "203.0.113.7" };
    expect((await worker.fetch(post(toolsList, ip), env)).status).toBe(200);
    expect((await worker.fetch(post(toolsList, ip), env)).status).toBe(200);
    const res = await worker.fetch(post(toolsList, ip), env);
    expect(res.status).toBe(429);
    expect(res.headers.get("Retry-After")).toBe("60");
    expect(res.headers.get("Access-Control-Allow-Origin")).toBe("*");
    expect((await json(res)).error).toBe("rate_limited");
    expect(keys).toEqual(["203.0.113.7", "203.0.113.7", "203.0.113.7"]);
  });

  it("lets requests through if the limiter throws", async () => {
    const env: Env = { MCP_RATE_LIMITER: { limit: async () => { throw new Error("boom"); } } };
    const warn = vi.spyOn(console, "warn").mockImplementation(() => {});
    expect((await worker.fetch(post(toolsList), env)).status).toBe(200);
    warn.mockRestore();
  });

  it("does not limit the health check", async () => {
    const { limiter } = fakeLimiter(0);
    const res = await worker.fetch(new Request("https://example.test/"), { MCP_RATE_LIMITER: limiter, DB: sliceDb() });
    expect(res.status).toBe(200);
    expect(limiter.limit).not.toHaveBeenCalled();
  });
});

describe("health", () => {
  it("reads the snapshot from the database", async () => {
    const res = await worker.fetch(new Request("https://example.test/health"), { DB: sliceDb() });
    expect(res.status).toBe(200);
    expect(await json(res)).toMatchObject({ status: "ok", snapshot_id: "pilot-slice-boston-robotics-ai-2026-12-18-v1", organizations: 25 });
  });

  it("reports 503 unavailable without a database", async () => {
    const res = await worker.fetch(new Request("https://example.test/health"), {});
    expect(res.status).toBe(503);
    expect((await json(res)).status).toBe("unavailable");
  });
});
