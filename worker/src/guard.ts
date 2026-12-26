// Request hygiene for /mcp: method allow-list, body size cap and per-IP rate limiting.
// Each check returns a Response to send back when the request is rejected, or null to continue.

import type { SqlDb } from "./store";

export interface Env {
  /** D1 database holding the pinned slice (slice/seed.sql). Missing → tools answer "unavailable". */
  DB?: SqlDb;
  /** Workers Rate Limiting binding (see wrangler.jsonc). Missing in unit tests; requests then pass. */
  MCP_RATE_LIMITER?: RateLimit;
}

export const ALLOWED_METHODS = ["GET", "POST", "DELETE", "OPTIONS"] as const;
export const MAX_BODY_BYTES = 64 * 1024;
/** Must match "simple.period" in wrangler.jsonc. The binding doesn't report reset times, so clients wait a full window. */
export const RATE_LIMIT_PERIOD_SECONDS = 60;

function jsonError(status: number, error: string, message: string, headers: Record<string, string> = {}): Response {
  return Response.json({ error, message }, { status, headers });
}

export function checkMethod(request: Request): Response | null {
  if ((ALLOWED_METHODS as readonly string[]).includes(request.method)) return null;
  return jsonError(405, "method_not_allowed", `Use one of: ${ALLOWED_METHODS.join(", ")}.`, {
    Allow: ALLOWED_METHODS.join(", "),
  });
}

/** Per-client key. CF-Connecting-IP is set by Cloudflare on every request; clients without it share one bucket. */
export function clientKey(request: Request): string {
  return request.headers.get("CF-Connecting-IP") ?? "unknown";
}

export async function checkRateLimit(request: Request, env: Env): Promise<Response | null> {
  const limiter = env.MCP_RATE_LIMITER;
  if (!limiter) return null; // no binding (tests, misconfiguration): let requests through
  try {
    const { success } = await limiter.limit({ key: clientKey(request) });
    if (success) return null;
  } catch (err) {
    // A limiter failure should not take the read-only API down with it.
    console.warn("rate limiter error; allowing request", err);
    return null;
  }
  return jsonError(
    429,
    "rate_limited",
    `Too many requests. Retry after ${RATE_LIMIT_PERIOD_SECONDS} seconds.`,
    { "Retry-After": String(RATE_LIMIT_PERIOD_SECONDS) },
  );
}

function tooLarge(): Response {
  return jsonError(413, "payload_too_large", `Request body must be at most ${MAX_BODY_BYTES} bytes.`);
}

/**
 * Reads the body up to MAX_BODY_BYTES. Returns either a 413 Response, or a copy of the request whose
 * body is the bytes already read. Checks Content-Length first, then counts bytes as they stream in,
 * so a missing or false Content-Length can't get past the cap.
 */
export async function limitBody(request: Request): Promise<Response | Request> {
  if (!request.body) return request;

  const declared = request.headers.get("Content-Length");
  if (declared !== null && Number(declared) > MAX_BODY_BYTES) return tooLarge();

  const reader = request.body.getReader();
  const chunks: Uint8Array[] = [];
  let size = 0;
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    size += value.byteLength;
    if (size > MAX_BODY_BYTES) {
      await reader.cancel();
      return tooLarge();
    }
    chunks.push(value);
  }

  const body = new Uint8Array(size);
  let at = 0;
  for (const c of chunks) {
    body.set(c, at);
    at += c.byteLength;
  }
  const headers = new Headers(request.headers);
  headers.delete("Content-Length"); // recomputed from the buffered body
  return new Request(request.url, { method: request.method, headers, body });
}
