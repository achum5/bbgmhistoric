import { createRoot } from "react-dom/client";
import { useState } from "react";
import { flushSync } from "react-dom";
import { LeadInBar } from "./ui/views/LiveGame/court3d/LeadInBar.tsx";
import { LeadInStoryCard } from "./ui/views/LiveGame/court3d/LeadInCard.tsx";
import { cardFontsOf, cardSkinOf } from "./ui/views/LiveGame/court3d/leadInSkin.ts";
import { addFonts } from "./ui/views/LiveGame/court3d/CustomScoreBug.tsx";
import { LeadInName } from "./ui/views/LiveGame/court3d/LeadInFeature.tsx";
import { OwnPicture } from "./ui/views/LiveGame/court3d/bugScale.ts";
import { parseLeadInBars } from "./common/leadInBar.ts";
const W = window as any;
// A sheet of in-arena graphics over stills: {cols, w, tall, cells: [{bg, title,
// bar, of, full} | {bg, card, ...} | {bg, star, t, skin}]}
const App = () => {
	const [s, set] = useState<any>({ cells: [] });
	W.__sheet = (x: any) => { for (const b of x.check ?? []) { const p = parseLeadInBars(b[1]); if (typeof p === "string") console.log("BAD", b[0], p); } for (const c of x.cells) { if (c.card) void addFonts(cardFontsOf(cardSkinOf(c.card.bars), c.card.bars)); } flushSync(() => set(x)); };
	return (
		<div style={{ display: "grid", gridTemplateColumns: `repeat(${s.cols}, ${s.w}px)`, gap: 6, background: "#777" }}>
			{s.cells.map((c: any, i: number) => (
				<div key={i} style={{ position: "relative", width: s.w, height: s.tall, overflow: "hidden", containerType: "inline-size", background: `url(${c.bg}) center/cover` }}>
					<OwnPicture.Provider value={s.w}>
						{c.bar ? <LeadInBar style={c.bar} {...c.of} state="in" full={c.full} /> : c.card ? <LeadInStoryCard {...c.card} skin={cardSkinOf(c.card.bars)} state="in" /> : <LeadInName {...c.name} state="in" />}
					</OwnPicture.Provider>
					<b style={{ position: "absolute", left: 4, top: 2, color: "#fff", font: "700 13px sans-serif", textShadow: "0 0 3px #000" }}>{c.title}</b>
				</div>
			))}
		</div>
	);
};
createRoot(document.getElementById("root")!).render(<App />);
W.__at = (ms: number) => { for (const a of document.getAnimations()) { a.pause(); const e = Number((a.effect as any).getComputedTiming().endTime); a.currentTime = Number.isFinite(e) ? Math.min(ms, e) : ms; } };
