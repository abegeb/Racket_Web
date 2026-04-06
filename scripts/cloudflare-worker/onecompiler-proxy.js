const DEFAULT_UPSTREAM_URL = "https://onecompiler.com/api/code/exec";

function parseAllowedOrigins(csv) {
  return String(csv || "")
    .split(",")
    .map((item) => item.trim())
    .filter(Boolean);
}

function resolveAllowOrigin(requestOrigin, allowedOrigins) {
  if (!requestOrigin) {
    return "*";
  }

  if (allowedOrigins.length === 0) {
    return requestOrigin;
  }

  if (allowedOrigins.includes("*")) {
    return "*";
  }

  return allowedOrigins.includes(requestOrigin) ? requestOrigin : null;
}

function applyCors(headers, allowOrigin) {
  if (!allowOrigin) {
    return;
  }

  headers.set("Access-Control-Allow-Origin", allowOrigin);
  headers.set("Access-Control-Allow-Methods", "POST, OPTIONS");
  headers.set("Access-Control-Allow-Headers", "Content-Type, Accept");
  headers.set("Access-Control-Max-Age", "86400");

  if (allowOrigin !== "*") {
    headers.set("Vary", "Origin");
  }
}

function jsonResponse(payload, status, allowOrigin) {
  const headers = new Headers({
    "Content-Type": "application/json; charset=utf-8",
    "Cache-Control": "no-store",
  });
  applyCors(headers, allowOrigin);
  return new Response(JSON.stringify(payload), { status, headers });
}

export default {
  async fetch(request, env) {
    const requestOrigin = request.headers.get("Origin");
    const allowedOrigins = parseAllowedOrigins(env.ALLOWED_ORIGINS);
    const allowOrigin = resolveAllowOrigin(requestOrigin, allowedOrigins);

    if (request.method === "OPTIONS") {
      if (requestOrigin && !allowOrigin) {
        return new Response("Origin not allowed", { status: 403 });
      }

      const headers = new Headers();
      applyCors(headers, allowOrigin || "*");
      return new Response(null, { status: 204, headers });
    }

    if (request.method !== "POST") {
      return jsonResponse(
        {
          isValid: false,
          message: "Method not allowed. Use POST.",
          simulatedEvaluation: null,
          errorLineIndex: null,
        },
        405,
        allowOrigin || "*"
      );
    }

    if (requestOrigin && !allowOrigin) {
      return jsonResponse(
        {
          isValid: false,
          message: "Origin not allowed.",
          simulatedEvaluation: null,
          errorLineIndex: null,
        },
        403,
        null
      );
    }

    const bodyText = await request.text();
    try {
      JSON.parse(bodyText);
    } catch {
      return jsonResponse(
        {
          isValid: false,
          message: "Invalid JSON body.",
          simulatedEvaluation: null,
          errorLineIndex: null,
        },
        400,
        allowOrigin || "*"
      );
    }

    const upstreamUrl = String(env.ONECOMPILER_UPSTREAM_URL || DEFAULT_UPSTREAM_URL).trim() || DEFAULT_UPSTREAM_URL;

    let upstreamResponse;
    try {
      upstreamResponse = await fetch(upstreamUrl, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "*/*",
        },
        body: bodyText,
      });
    } catch (error) {
      return jsonResponse(
        {
          isValid: false,
          message: `Proxy upstream network error: ${String(error)}`,
          simulatedEvaluation: null,
          errorLineIndex: null,
        },
        502,
        allowOrigin || "*"
      );
    }

    const upstreamBody = await upstreamResponse.text();
    const headers = new Headers({
      "Content-Type": upstreamResponse.headers.get("Content-Type") || "application/json; charset=utf-8",
      "Cache-Control": "no-store",
    });
    applyCors(headers, allowOrigin || "*");

    return new Response(upstreamBody, {
      status: upstreamResponse.status,
      headers,
    });
  },
};
