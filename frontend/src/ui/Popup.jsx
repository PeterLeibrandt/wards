import { useEffect, useId, useRef } from "react";
import X from "lucide-react/dist/esm/icons/x.mjs";
import { C } from "./colours.js";
import { Button } from "./Buttons.jsx";
import { WARNINGS } from "../rules/warnings.js";

// The browser's own dialog keeps the keyboard inside and closes on Escape.
export function Popup({ title, onClose, wide, children }) {
  const ref = useRef(null);
  const titleId = useId();
  useEffect(() => {
    const dialog = ref.current;
    dialog.showModal();
    dialog.querySelector("[data-start-here]")?.focus();
    const before = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => { document.body.style.overflow = before; dialog.close(); };
  }, []);
  return (
    <dialog ref={ref} aria-labelledby={titleId} onCancel={(e) => { e.preventDefault(); onClose(); }} onClick={(e) => { if (e.target === ref.current) onClose(); }}
      style={{ border: 0, borderRadius: 12, padding: 0, width: "calc(100% - 32px)", maxWidth: wide ? 460 : 360, maxHeight: "85vh", color: C.text }}>
      <div style={{ padding: 18 }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 14 }}>
          <h2 id={titleId} style={{ fontSize: 15, fontWeight: 700, margin: 0 }}>{title}</h2>
          <button type="button" aria-label="Close" onClick={onClose} style={{ border: 0, background: "none", cursor: "pointer", color: C.sub, padding: 8, margin: -8 }}><X size={18} /></button>
        </div>
        {children}
      </div>
    </dialog>
  );
}

// kind: "final" or "important", as listed in decisions_5.
export function WarningPopup({ kind, title, details, onBack, onConfirm }) {
  const w = WARNINGS[kind];
  const [color, background] = kind === "final" ? [C.red, C.redBg] : [C.amber, C.amberBg];
  return (
    <Popup title={title} onClose={onBack}>
      <p style={{ margin: "0 0 12px", padding: 10, borderRadius: 8, fontSize: 13, fontWeight: 600, color, background }}>{w.message}</p>
      <dl style={{ margin: "0 0 14px", fontSize: 13 }}>
        {details.map(([name, value]) => (
          <div key={name} style={{ display: "flex", justifyContent: "space-between", gap: 12, padding: "6px 0", borderBottom: `1px solid ${C.border}` }}>
            <dt style={{ color: C.sub }}>{name}</dt><dd style={{ margin: 0, fontWeight: 600, textAlign: "right", overflowWrap: "anywhere" }}>{value}</dd>
          </div>
        ))}
      </dl>
      <div style={{ display: "flex", gap: 8 }}>
        <Button look="secondary" data-start-here onClick={onBack} style={{ flex: 1 }}>Go back</Button>
        <Button look={kind === "final" ? "danger" : "primary"} onClick={onConfirm} style={{ flex: 1 }}>Confirm</Button>
      </div>
    </Popup>
  );
}
