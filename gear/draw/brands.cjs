// The makers' marks for gear: each a 128 px square, all in black (a thread that shows on any cloth).
const { chromium } = require("/home/user/zengmcloud/node_modules/playwright"); const fs = require("fs");
const icon = (n) => { const d = fs.readFileSync(`/tmp/ref/si/package/icons/${n}.svg`, "utf8").match(/ d="([^"]+)"/)[1]; return `<path d="${d}"/>`; };
const text = (t, s = 34, w = 116, more = "") => `<text x="64" y="${64 + s * 0.36}" font-family="Liberation Sans, DejaVu Sans" font-weight="bold" font-size="${s}" text-anchor="middle" textLength="${w}" lengthAdjust="spacingAndGlyphs" ${more}>${t}</text>`;
const at = (body, k = 4.6, dx = 0, dy = 0) => `<g transform="translate(${64 + dx} ${64 + dy}) scale(${k}) translate(-12 -12)">${body}</g>`;
const star = (x, y, r) => `<path d="M${Array.from({ length: 10 }, (_, i) => { const t = -Math.PI / 2 + (i * Math.PI) / 5, q = i % 2 ? r * 0.4 : r; return `${x + Math.cos(t) * q} ${y + Math.sin(t) * q}`; }).join("L")}Z"/>`;
const M = {
 nike: at(icon("nike")), jordan: at(icon("jordan"), 4), adidas: at(icon("adidas"), 4.4), "under-armour": at(icon("underarmour"), 4.6), puma: at(icon("puma"), 4.4), reebok: at(icon("reebok"), 4.7), "new-balance": at(icon("newbalance"), 4.5), fila: at(icon("fila"), 4.7),
 anta: at(icon("anta").replace(/z.*"/i, 'z"'), 4.7, 0, 12), "li-ning": at(icon("lining"), 4.7),
 converse: star(38, 64, 22) + '<path d="M58 30 H82 L110 64 L82 98 H58 L86 64Z"/>', and1: text("AND1", 40, 108, 'font-style="italic"'), mcdavid: text("McDAVID", 28), stance: text("STANCE", 28), "361": text("361°", 46, 104, 'font-style="italic"'), rigorer: text("RIGORER", 26, 116, 'font-style="italic"'), "shock-doctor": `<g transform="translate(0 -15)">${text("SHOCK", 26, 100)}</g><g transform="translate(0 15)">${text("DOCTOR", 26, 100)}</g>`, bauerfeind: text("BAUERFEIND", 24), zamst: text("ZAMST", 32), mueller: text("Mueller", 32), spalding: text("SPALDING", 26, 116, 'font-style="italic"'),
 peak: '<path fill-rule="evenodd" d="M64 22 L112 104 H16Z M64 56 L42 92 H86Z"/>', skechers: '<path d="M96 40 H52 Q34 40 34 53 Q34 64 52 64 H78 Q94 64 94 76 Q94 90 76 90 H32" fill="none" stroke="#000" stroke-width="13"/>',
 "way-of-wade": '<path d="M18 36 L42 94 L64 50 L86 94 L110 36" fill="none" stroke="#000" stroke-width="13" stroke-linejoin="round"/>',
};
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 128, height: 128 } }); fs.mkdirSync("marks/brands", { recursive: true });
 for (const [n, s] of Object.entries(M)) { await p.setContent(`<style>*{margin:0}svg{display:block}</style><svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">${s}</svg>`); await p.screenshot({ path: `marks/brands/${n}.png`, omitBackground: true }); }
 await b.close(); })();
