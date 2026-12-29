import { useId } from "react";
import ChevronDown from "lucide-react/dist/esm/icons/chevron-down.mjs";
import { C } from "./colours.js";
import { isOther, otherTextMissing } from "../rules/other.js";

const box = { width: "100%", padding: "9px 10px", borderRadius: 7, border: `1px solid ${C.border}`, fontSize: 13.5, background: "#fff", color: C.text };
const labelLook = { display: "block", fontSize: 12, fontWeight: 600, color: C.sub, marginBottom: 5, padding: 0 };

function Row({ id, label, needed, children }) {
  return (
    <div style={{ marginBottom: 12 }}>
      <label htmlFor={id} style={labelLook}>{label}{needed && " (needed)"}</label>
      {children}
    </div>
  );
}

export function TextField({ label, needed, value, onChange, lines, ...rest }) {
  const id = useId();
  const props = { ...rest, id, value, "aria-required": needed || undefined, onChange: (e) => onChange(e.target.value) };
  return (
    <Row id={id} label={label} needed={needed}>
      {lines ? <textarea {...props} rows={lines} style={{ ...box, resize: "vertical" }} /> : <input {...props} style={box} />}
    </Row>
  );
}

// Starts empty on purpose: a pre-chosen answer nobody checked would spoil the study data.
export function ChoiceField({ label, needed, value, onChange, options, otherText = "", onOtherText, emptyLabel = "Not recorded" }) {
  const id = useId();
  const missing = otherTextMissing(value, otherText);
  return (
    <>
      <Row id={id} label={label} needed={needed}>
        <div style={{ position: "relative" }}>
          <select id={id} value={value} aria-required={needed || undefined} onChange={(e) => onChange(e.target.value)} style={{ ...box, paddingRight: 30, appearance: "none" }}>
            <option value="">{needed ? "Choose" : emptyLabel}</option>
            {options.map((o) => <option key={o} value={o}>{o}</option>)}
          </select>
          <ChevronDown size={14} aria-hidden="true" style={{ position: "absolute", right: 10, top: 12, color: C.sub, pointerEvents: "none" }} />
        </div>
      </Row>
      {isOther(value) && <TextField label={`Specify: ${label.toLowerCase()}`} needed value={otherText} onChange={onOtherText} />}
      {missing && <p style={{ fontSize: 11.5, color: C.amber, margin: "-6px 0 12px" }}>Please type what “Other” means.</p>}
    </>
  );
}

export function ButtonChoice({ label, needed, value, onChange, options }) {
  return (
    <fieldset style={{ border: 0, padding: 0, margin: "0 0 12px", minWidth: 0 }}>
      <legend style={labelLook}>{label}{needed && " (needed)"}</legend>
      <div style={{ display: "flex", gap: 6, flexWrap: "wrap" }}>
        {options.map((o) => {
          const on = value === o;
          return <button key={o} type="button" aria-pressed={on} onClick={() => onChange(o)} style={{ flex: "1 1 auto", padding: 8, borderRadius: 7, cursor: "pointer", border: `1px solid ${on ? C.primary : C.border}`, background: on ? C.primaryLight : "#fff", color: on ? C.primary : C.text, fontWeight: 600, fontSize: 13 }}>{o}</button>;
        })}
      </div>
    </fieldset>
  );
}
