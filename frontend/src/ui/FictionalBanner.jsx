import { C } from "./colours.js";

export function FictionalBanner() {
  return (
    <div role="note" style={{ position: "sticky", top: 0, zIndex: 40, background: C.amberBg, color: "#6B430A", borderBottom: `1px solid ${C.amber}`, padding: "8px 14px", fontSize: 13, textAlign: "center" }}>
      <strong>Fictional data only.</strong> Never enter real patient information.
    </div>
  );
}
