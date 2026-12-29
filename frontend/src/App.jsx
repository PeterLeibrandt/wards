import { useState } from "react";
import { C } from "./ui/colours.js";
import { FictionalBanner } from "./ui/FictionalBanner.jsx";
import { Badge } from "./ui/Badge.jsx";
import { Button, SmallButton, TabButton } from "./ui/Buttons.jsx";
import { ButtonChoice, ChoiceField, TextField } from "./ui/Fields.jsx";
import { WarningPopup } from "./ui/Popup.jsx";
import { DemoData } from "./screens/DemoData.jsx";

const panel = { background: C.panel, border: `1px solid ${C.border}`, borderRadius: 10, padding: 14, marginBottom: 14 };
const heading = { fontSize: 15, fontWeight: 700, margin: "0 0 12px" };

const EXAMPLES = {
  important: { title: "Example: move to another ward", details: [["From", "Ward A"], ["To", "Ward B"]] },
  final: { title: "Example: operation done", details: [["Start", "08:15"], ["Finish", "09:40"]] },
};

// Steps 1.1 and 1.2: the shared look and the fictional data. Step 1.3 replaces this page with the tabs.
export default function App() {
  const [side, setSide] = useState("");
  const [reason, setReason] = useState("");
  const [reasonText, setReasonText] = useState("");
  const [note, setNote] = useState("");
  const [warning, setWarning] = useState(null);
  const [result, setResult] = useState("");

  return (
    <>
      <FictionalBanner />
      <main style={{ maxWidth: 760, margin: "0 auto", padding: "18px 14px" }}>
        <div style={{ fontSize: 12, fontWeight: 600, color: C.sub }}>Themba Hospital · Orthopaedic Department</div>
        <h1 style={{ fontSize: 22, margin: "4px 0 6px" }}>Ward Operations Dashboard</h1>
        <p style={{ fontSize: 14, color: C.sub, margin: "0 0 16px" }}>The new version is being built. This page shows the fictional patients, and how buttons, forms and warnings will look.</p>

        <DemoData />

        <section style={panel} aria-labelledby="buttons">
          <h2 id="buttons" style={heading}>Buttons and labels</h2>
          <div style={{ display: "flex", gap: 6, flexWrap: "wrap", marginBottom: 12 }}><TabButton active>Chosen tab</TabButton><TabButton>Other tab</TabButton><SmallButton>Small button</SmallButton></div>
          <div style={{ display: "flex", gap: 6, flexWrap: "wrap" }}>
            <Badge>Under care</Badge><Badge tone="amber">Awaiting operation</Badge><Badge tone="blue">Booked for theatre</Badge><Badge tone="green">Post-op</Badge><Badge tone="red">Emergency</Badge><Badge tone="purple">Paediatric</Badge>
          </div>
        </section>

        <section style={panel} aria-labelledby="form">
          <h2 id="form" style={heading}>Form</h2>
          <ButtonChoice label="Side" value={side} onChange={setSide} options={["Left", "Right", "Both"]} />
          <ChoiceField label="Reason" needed value={reason} onChange={setReason} options={["No theatre time", "Awaiting implant", "Other"]} otherText={reasonText} onOtherText={setReasonText} />
          <TextField label="Note" lines={3} value={note} onChange={setNote} />
        </section>

        <section style={panel} aria-labelledby="warnings">
          <h2 id="warnings" style={heading}>Warnings before a decision</h2>
          <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
            <Button onClick={() => setWarning("important")}>Important decision</Button>
            <Button look="danger" onClick={() => setWarning("final")}>Final decision</Button>
          </div>
          <p role="status" aria-label="Example decision" style={{ fontSize: 13, margin: "12px 0 0", minHeight: 18 }}>{result}</p>
        </section>
      </main>
      {warning && <WarningPopup kind={warning} {...EXAMPLES[warning]} onBack={() => { setWarning(null); setResult("Nothing was changed."); }} onConfirm={() => { setWarning(null); setResult("Confirmed."); }} />}
    </>
  );
}
