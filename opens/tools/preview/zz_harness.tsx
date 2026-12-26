import { createRoot } from "react-dom/client";
import { useState } from "react";
import { flushSync } from "react-dom";
import { LeadInOpening } from "./ui/views/LiveGame/court3d/LeadInOpening.tsx";
import { LeadInBar } from "./ui/views/LiveGame/court3d/LeadInBar.tsx";
import { broadcastOpenOf, openParts, openTimes } from "./ui/views/LiveGame/court3d/broadcastOpen.ts";
import { parseLeadInBars } from "./common/leadInBar.ts";
const W = window as any;
const App = () => {
	const [s, set] = useState<any>({});
	W.__set = (x: any) => flushSync(() => set(x));
	if (!s.info) return null;
	return (
		<div style={{ position: "fixed", inset: 0, background: s.turn === "open" ? "#6a7a58 url(/arena.jpg) center/cover" : "#000", containerType: "inline-size", overflow: "hidden" }}>
			{s.bar ? (
				<LeadInBar style={s.bar} {...s.of} state={s.state} full={s.full} />
			) : (
				<LeadInOpening key={s.key} parts={s.parts} info={s.info} turn={s.turn} openMs={s.times.open} stillRef={W.__still} still={s.parts.over !== undefined} />
			)}
		</div>
	);
};
W.__still = { current: null };
W.__open = (bars: any, bug: any, info: any, extra: any) => {
	if (bars) { const p = parseLeadInBars(bars); if (typeof p === "string") throw new Error(p); }
	const parts = openParts(broadcastOpenOf({ bars, bug, ...extra })!);
	return { parts, times: openTimes(parts), info };
};
createRoot(document.getElementById("root")!).render(<App />);
W.__at = (ms: number) => {
	for (const a of document.getAnimations()) { a.pause(); a.currentTime = (a.effect as any).getComputedTiming().iterations === Infinity ? ms : Math.min(ms, Number((a.effect as any).getComputedTiming().endTime)); }
};
