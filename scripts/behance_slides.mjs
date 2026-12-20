// Renders every section of the slot pages as a 1400 px wide image for a Behance project.
// Usage: node scripts/behance_slides.mjs <outDir> [en|ru]      (needs Playwright: npm i playwright)
// Videos appear as their posters; upload the .mp4 files next to them.
import { mkdir } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { dirname, join, resolve } from "node:path";
import http from "node:http";
import { readFile } from "node:fs/promises";
import { extname, normalize } from "node:path";
// Tiny static server for the run: web fonts do not load from file://.
const TYPES = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".webp": "image/webp", ".jpg": "image/jpeg", ".png": "image/png", ".mp4": "video/mp4", ".woff2": "font/woff2", ".svg": "image/svg+xml" };
const serve = (dir) => new Promise((ready) => { const s = http.createServer(async (q, r) => { try { const p = normalize(decodeURIComponent(new URL(q.url, "http://x").pathname)); const data = await readFile(join(dir, p.endsWith("\\") || p.endsWith("/") ? p + "index.html" : p)); r.writeHead(200, { "Content-Type": TYPES[extname(p)] ?? "application/octet-stream" }).end(data); } catch { r.writeHead(404).end(); } }).listen(0, "127.0.0.1", () => ready({ url: `http://127.0.0.1:${s.address().port}`, close: () => s.close() })); });


const { chromium } = await import(process.env.PLAYWRIGHT ?? "playwright");
const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const out = resolve(process.argv[2] ?? "behance");
const lang = process.argv[3] ?? "en";
const web = await serve(root);
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1400, height: 900 }, deviceScaleFactor: 2, reducedMotion: "reduce" });

for (const slug of ["hot-queen", "candy-lab", "midnight-mail"]) {
  const dir = join(out, slug);
  await mkdir(dir, { recursive: true });
  const page = await ctx.newPage();
  await page.goto(`${web.url}/${lang === "ru" ? "ru/" : ""}${slug}.html`);
  // Static page for the camera: no fixed header, no back link, every image loaded.
  await page.addStyleTag({ content: ".nav,.cursor,.curtain,.cs-back,.cs-next,.contact,.sl-note{display:none!important} .cs-hero{padding-top:72px!important} video{background:#000}" });
  await page.evaluate(async () => {
    document.querySelectorAll("img").forEach((i) => (i.loading = "eager"));
    document.querySelectorAll("video").forEach((v) => (v.controls = false));
    await Promise.all([...document.images].map((i) => i.decode().catch(() => {})));
    await document.fonts.ready;
  });
  await page.waitForTimeout(600);
  const sections = await page.locator("main > section:visible").all();
  let n = 1;
  for (const s of sections) await s.screenshot({ path: join(dir, `${String(n++).padStart(2, "0")}.png`) });
  console.log(slug, n - 1, "slides");
  await page.close();
}
await browser.close();
web.close();
