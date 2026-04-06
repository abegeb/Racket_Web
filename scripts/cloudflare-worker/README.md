# Cloudflare Worker: OneCompiler Proxy

This worker forwards browser requests to the OneCompiler exec API and adds CORS headers so static web builds can call it.

Scope:
- Use this only for web/browser deployments.
- Desktop/local Python runtime does not require this proxy.

## Important

A Cloudflare Worker runs at the edge (server-side), not inside the client browser.
A Service Worker in the browser cannot bypass cross-origin API restrictions for third-party endpoints.

## Files

- `onecompiler-proxy.js`: worker source code

## Deploy (Cloudflare dashboard, no local Node tooling required)

1. Go to Cloudflare Dashboard.
2. Open `Workers & Pages`.
3. Create a new Worker.
4. Replace the default code with `onecompiler-proxy.js`.
5. Add Worker variables:
   - `ONECOMPILER_UPSTREAM_URL` = `https://onecompiler.com/api/code/exec`
   - `ALLOWED_ORIGINS` = `https://silvap.pages.uni-marburg.io,http://localhost:8550,http://127.0.0.1:8550`
6. Deploy.
7. Copy the deployed Worker URL, for example:
   - `https://racket-onecompiler-proxy.<your-subdomain>.workers.dev`

## App wiring

Set your app env var to the Worker URL:

```env
ONECOMPILER_WEB_PROXY_URL=https://racket-onecompiler-proxy.<your-subdomain>.workers.dev
```

Then rebuild and redeploy web:

```cmd
uv run build-web
```

Tip:
- For local web runs from localhost, direct OneCompiler calls may work without a proxy.
- For GitHub Pages/static origins, prefer setting `ONECOMPILER_WEB_PROXY_URL`.

## Quick verification

From browser DevTools network tab, check `POST` to your Worker URL. The response should include:

- `Access-Control-Allow-Origin`
- `Access-Control-Allow-Methods`
- `Access-Control-Allow-Headers`

If Check Syntax still fails, verify `ALLOWED_ORIGINS` includes your exact site origin.
