import assert from "node:assert/strict";
import test from "node:test";
import worker from "./onecompiler-proxy.js";

const origin = "https://gebrekidan-berhe.github.io";
const program = {
  _id: "43kvxnj68",
  properties: { language: "racket", files: [{ name: "main.rkt", content: "#lang racket/base\n(list 1 0)" }] },
};
function request(method, body, site = origin) {
  const headers = { "Content-Type": "application/json" };
  if (site) headers.Origin = site;
  return new Request("https://example.workers.dev/", { method, headers, body });
}

test("Pages preflight accepts only the configured site", async () => {
  const result = await worker.fetch(request("OPTIONS"), {});
  assert.equal(result.status, 204);
  assert.equal(result.headers.get("Access-Control-Allow-Origin"), origin);
  for (const site of [null, "https://example.org", origin + ".example.org"]) {
    for (const method of ["OPTIONS", "POST"]) {
      const denied = await worker.fetch(request(method, undefined, site), {});
      assert.equal(denied.status, 403);
      assert.equal(denied.headers.get("Access-Control-Allow-Origin"), null);
    }
  }
});

test("rejects malformed, oversized and unrelated requests", async () => {
  for (const [body, status] of [["{", 400], ["x".repeat(262145), 413],
    [JSON.stringify({ properties: { language: "python" } }), 400]]) {
    assert.equal((await worker.fetch(request("POST", body), {})).status, status);
  }
});

test("forwards the Racket program and returns results with CORS headers", async t => {
  t.mock.method(globalThis, "fetch", async (url, init) => {
    assert.equal(url, "https://onecompiler.com/api/code/exec");
    assert.deepEqual(JSON.parse(init.body).properties.files, program.properties.files);
    return Response.json({ stdout: "'(1 0)" });
  });
  const result = await worker.fetch(request("POST", JSON.stringify(program)), {});
  assert.equal(result.status, 200);
  assert.equal(result.headers.get("Access-Control-Allow-Origin"), origin);
  assert.equal((await result.json()).stdout, "'(1 0)");
});
