const { chromium } = require("playwright"); const fs = require("fs");
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2])); const b = await chromium.launch(); let i = 0;
  await Promise.all([0, 1, 2].map(async () => { while (i < jobs.length) { const j = jobs[i++];
    const p = await b.newPage({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: j.k });
    await p.goto("file://" + j.html); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: j.out, omitBackground: j.clear }); await p.close(); } }));
  await b.close();
})();
