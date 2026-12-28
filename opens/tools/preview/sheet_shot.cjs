// node sheet_shot.cjs sheet.json out.jpg [ms] : the sheet's graphics, `ms` in (9000: all in)
const { chromium } = require("playwright"); const fs = require("fs");
const RAW = "https://raw.githubusercontent.com/achum5/bbgmhistoric/main/";
(async () => { const [f, out, ms] = process.argv.slice(2); const j = JSON.parse(fs.readFileSync(f, "utf8").replaceAll(RAW, "/hist/")); const rows = Math.ceil(j.cells.length / j.cols);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: j.cols * (j.w + 6), height: rows * (j.tall + 6) }, deviceScaleFactor: j.dpr || 1 });
  p.on("console", (m) => console.log(m.text().slice(0, 300))); p.on("pageerror", (e) => console.log("ERR", e.message)); p.on("response", (r) => { if (r.status() >= 400) console.log(r.status(), r.url().slice(0, 140)); });
  await p.goto("http://localhost:8770/s.html"); await p.waitForFunction(() => window.__sheet); await p.evaluate((j) => window.__sheet(j), j);
  await p.waitForLoadState("networkidle"); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(1500); await p.evaluate((ms) => window.__at(ms), +(ms || 9000)); await p.waitForTimeout(200);
  await p.screenshot({ path: out, type: "jpeg", quality: 88 }); await b.close(); })();
