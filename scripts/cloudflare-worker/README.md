# RacketList OneCompiler proxy

The [GitHub Pages app](https://gebrekidan-berhe.github.io/Racket_Web/) sends
Check Syntax and Run requests to `https://racket-compiler.abegeb07.workers.dev`.
Desktop and local Python web sessions contact OneCompiler directly.

## Update the Worker

1. Open Cloudflare **Workers & Pages → racket-compiler → Edit code**.
2. Replace the contents of `worker.js` with [onecompiler-proxy.js](onecompiler-proxy.js).
3. Click **Deploy**, then verify the preflight below.

The Worker defaults to the origin `https://gebrekidan-berhe.github.io` and
the upstream URL `https://onecompiler.com/api/code/exec`. No variables are
required. To change the browser origins, set the text variable `ALLOWED_ORIGINS`
in **Settings → Variables and Secrets** and deploy. The comma-separated list
replaces the default. Use origins without paths or trailing slashes.

The Worker accepts a single Racket file named `main.rkt` and limits request
bodies to 256 KiB. It forwards programs to OneCompiler with public visibility.
Avoid submitting secrets or private information. CORS controls browser access.
Other clients can supply their own Origin header.

## Update the app

GitHub Pages and the Worker deploy separately. When changing the Worker URL,
update the `ONECOMPILER_WEB_PROXY_URL` default in
[config.py](../../src/racket_list/config.py) and push to `main` to rebuild Pages.
Changing the Worker's origin list alone requires no app rebuild.

## Verify

Run the offline tests with Node.js 22.11 or later from the repository root.

```bash
node --test scripts/cloudflare-worker/proxy.test.mjs
```

Check the deployed Worker's browser permissions.

```bash
curl -i -X OPTIONS https://racket-compiler.abegeb07.workers.dev/ \
  -H 'Origin: https://gebrekidan-berhe.github.io' \
  -H 'Access-Control-Request-Method: POST' \
  -H 'Access-Control-Request-Headers: content-type'
```

Expect HTTP 204 with `Access-Control-Allow-Origin: https://gebrekidan-berhe.github.io`.
Visiting the Worker URL directly sends a GET without the app origin and returns
403 by design. Test an expression with **Check Syntax** in the Pages app.
