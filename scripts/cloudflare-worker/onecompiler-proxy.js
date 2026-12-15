const DEFAULT_ORIGIN = "https://gebrekidan-berhe.github.io";
const UPSTREAM = "https://onecompiler.com/api/code/exec";
const MAX_BYTES = 256 * 1024;

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin");
    const allowed = (env.ALLOWED_ORIGINS || DEFAULT_ORIGIN)
      .split(",")
      .map(value => value.trim());

    if (!origin || !allowed.includes(origin)) {
      return new Response("Origin not allowed", { status: 403 });
    }

    const headers = {
      "Access-Control-Allow-Origin": origin,
      "Access-Control-Allow-Methods": "POST, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type, Accept",
      "Access-Control-Max-Age": "86400",
      "Vary": "Origin",
      "Cache-Control": "no-store",
    };
    const error = (status, message) => Response.json({ message }, { status, headers });

    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers });
    }
    if (request.method !== "POST") return error(405, "Use POST.");
    const type = request.headers.get("Content-Type")?.split(";")[0].trim().toLowerCase();
    if (type !== "application/json") return error(415, "Expected JSON.");
    if (!request.body) return error(400, "Missing request body.");
    if (Number(request.headers.get("Content-Length")) > MAX_BYTES) {
      return error(413, "Request too large.");
    }

    // Bound the request even when the client omits Content-Length.
    let payload;
    try {
      const reader = request.body.getReader();
      const decoder = new TextDecoder();
      let size = 0;
      let text = "";
      while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        size += value.byteLength;
        if (size > MAX_BYTES) {
          await reader.cancel();
          return error(413, "Request too large.");
        }
        text += decoder.decode(value, { stream: true });
      }
      payload = JSON.parse(text + decoder.decode());
    } catch {
      return error(400, "Invalid JSON.");
    }
    const files = payload?.properties?.files;
    if (payload?.properties?.language !== "racket" ||
        !Array.isArray(files) || files.length !== 1 ||
        files[0]?.name !== "main.rkt" || typeof files[0].content !== "string" ||
        typeof payload._id !== "string" || !/^[a-zA-Z0-9_-]{1,64}$/.test(payload._id)) {
      return error(400, "Expected a RacketList program.");
    }

    // Forward only the fields used by Check Syntax and Run.
    const body = JSON.stringify({
      _id: payload._id, title: payload._id, type: "code", visibility: "public",
      properties: {
        language: "racket",
        files: [{ name: "main.rkt", content: files[0].content }],
        stdin: null,
      },
      user: { _id: null },
    });
    try {
      const response = await fetch(env.ONECOMPILER_UPSTREAM_URL || UPSTREAM, {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "*/*" },
        body,
      });
      return new Response(response.body, {
        status: response.status,
        headers: {
          ...headers,
          "Content-Type": response.headers.get("Content-Type") || "application/json",
        },
      });
    } catch {
      return error(502, "Could not reach OneCompiler.");
    }
  },
};
