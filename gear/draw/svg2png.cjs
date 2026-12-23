// node svg2png.cjs in.svg w h out.png [in w h out ...]
const { chromium } = require("/home/user/zengmcloud/node_modules/playwright"); const fs = require("fs");
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 1600 } });
const a = process.argv.slice(2); for (let i = 0; i < a.length; i += 4) { const [f, w, h, o] = a.slice(i, i + 4);
await p.setContent(`<style>*{margin:0}svg{display:block;width:${w}px;height:${h}px}</style>${fs.readFileSync(f, "utf8")}`); await p.screenshot({ path: o, omitBackground: true, clip: { x: 0, y: 0, width: +w, height: +h } }); }
await b.close(); })();
