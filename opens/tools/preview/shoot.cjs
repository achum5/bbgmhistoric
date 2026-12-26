// node shoot.cjs job.json : {name, bars|null, bug, extra, info, shots:[[turn,ms],...]}
const { chromium } = require("playwright"); const fs = require("fs");
const RAW = "https://raw.githubusercontent.com/achum5/bbgmhistoric/main/";
(async () => {
  const jobs = process.argv.slice(2).map((f) => JSON.parse(fs.readFileSync(f, "utf8").replaceAll(RAW, "/hist/")));
  const b = await chromium.launch();
  await Promise.all(jobs.flatMap((j) => [["d", 960, 540], ["m", 390, 292]].map(async ([k, w, h]) => {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: k === "m" ? 1.5 : 1 });
    p.on("pageerror", (e) => console.log("ERR", j.name, e.message));
    p.on("requestfailed", (r) => console.log("MISS", r.url().slice(0, 150)));
    p.on("response", (r) => { if (r.status() >= 400) console.log(r.status(), r.url().slice(0, 150)); });
    await p.goto("http://localhost:8770/i.html"); await p.waitForFunction(() => window.__set);
    await p.evaluate((j) => { window.__s = window.__open(j.bars, j.bug, j.info, j.extra || {}); if (window.__s.parts.over && j.still) window.__st = j.still; }, j);
    if (k === "d") console.log(j.name, JSON.stringify(await p.evaluate(() => window.__s.times)));
    await p.evaluate(() => window.__set({ ...window.__s, turn: "black", key: 1 }));
    if (j.still) await p.evaluate(async (src) => { const i = new Image(); i.src = src; await i.decode(); const c = window.__still.current; if (c) { c.width = 1280; c.height = 720; c.getContext("2d").drawImage(i, 0, 0, 1280, 720); } }, j.still);
    await p.waitForTimeout(700); await p.waitForLoadState("networkidle");
    await p.evaluate(() => document.fonts.ready);
    let turn = "black", n = 0;
    for (const [t, ms] of j.shots) {
      if (k === "m" && !(j.m || []).includes(n)) { n++; continue; }
      if (t !== turn) { await p.evaluate((t) => window.__set({ ...window.__s, turn: t, key: 1 }), t); turn = t; }
      await p.evaluate((ms) => window.__at(ms), ms);
      await p.screenshot({ path: `/tmp/o/out/${j.name}_${k}_${String(n).padStart(2, "0")}.jpg`, type: "jpeg", quality: 90 }); n++;
    }
    await p.close();
  })));
  await b.close();
})();
