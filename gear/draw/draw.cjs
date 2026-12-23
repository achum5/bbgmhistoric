// node draw.cjs [name...]: each shoe to shoes/<brand>/<name>.png
const { chromium } = require("/home/user/zengmcloud/node_modules/playwright"); const fs = require("fs"); const k = require("./kit.cjs"); const S = require("./shoes.cjs");
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 640, height: 400 } }); const only = process.argv.slice(2);
for (const [n, s] of Object.entries(S)) { if (only.length && !only.includes(n)) continue; const H = k.heightOf(s.cut); const out = `M-1 -1 L${k.PROFILE[s.cut][1].map((v, i) => `${i === 0 ? -1 : i === 10 ? 641 : i * 64} ${(v * H).toFixed(1)}`).join("L")} L641 -1Z`;
const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${H}" width="640" height="${H}"><clipPath id="shoe"><path d="${out}"/></clipPath><g transform="translate(0 ${H}) scale(1 -1)"><g clip-path="url(#shoe)">${k.fill(k.ALL)}${s.draw(s.cut)}</g></g></svg>`;
await p.setContent(`<style>*{margin:0}svg{display:block}</style>${svg}`); fs.mkdirSync(`shoes/${n.split("/")[0]}`, { recursive: true }); await p.screenshot({ path: `shoes/${n}.png`, omitBackground: true, clip: { x: 0, y: 0, width: 640, height: H } }); }
await b.close(); })();
