import { C } from "./colours.js";

const LOOKS = {
  primary: { background: C.primary, color: "#fff", border: `1px solid ${C.primary}` },
  secondary: { background: "#fff", color: C.text, border: `1px solid ${C.border}` },
  danger: { background: C.red, color: "#fff", border: `1px solid ${C.red}` },
};

export function Button({ look = "primary", style, children, ...rest }) {
  return (
    <button type="button" {...rest} style={{ padding: 10, borderRadius: 8, fontWeight: 700, fontSize: 14, cursor: "pointer", ...LOOKS[look], ...style }}>
      {children}
    </button>
  );
}

export function SmallButton({ danger, children, ...rest }) {
  return (
    <button type="button" {...rest} style={{ display: "flex", alignItems: "center", gap: 4, fontSize: 11, fontWeight: 600, padding: "6px 7px", borderRadius: 6, border: `1px solid ${C.border}`, background: "#fff", color: danger ? C.red : C.text, cursor: "pointer" }}>
      {children}
    </button>
  );
}

export function TabButton({ active, children, ...rest }) {
  return (
    <button type="button" aria-pressed={active} {...rest} style={{ padding: "7px 14px", borderRadius: 8, border: `1px solid ${active ? C.primary : C.border}`, background: active ? C.primary : "#fff", color: active ? "#fff" : C.text, fontWeight: 600, fontSize: 13, cursor: "pointer" }}>
      {children}
    </button>
  );
}
