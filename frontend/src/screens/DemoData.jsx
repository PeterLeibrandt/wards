import { useCallback, useEffect, useState } from "react";
import { demo, patients, setup } from "../data/index.js";
import { ageGroup, isPaediatric } from "../rules/age.js";
import { Badge } from "../ui/Badge.jsx";
import { Button } from "../ui/Buttons.jsx";
import { C } from "../ui/colours.js";
import { WarningPopup } from "../ui/Popup.jsx";

const TONES = { "Awaiting operation": "amber", "Booked for theatre": "blue", "Post-op": "green" };
const cell = { padding: "7px 8px", borderBottom: `1px solid ${C.border}`, textAlign: "left", verticalAlign: "top" };

async function inWard() {
  const [people, admissions, stays, wards] = await Promise.all([patients.patients(), patients.admissions(), patients.stays(), setup.wards()]);
  return admissions.filter((a) => !a.closedAt).map((a) => {
    const stay = stays.find((s) => s.admissionId === a.id && !s.to);
    return { ...people.find((p) => p.id === a.patientId), id: a.id, status: a.status, ward: wards.find((w) => w.id === stay?.wardId)?.name ?? "No ward" };
  });
}

export function DemoData() {
  const [rows, setRows] = useState(null);
  const [asking, setAsking] = useState(false);
  const [message, setMessage] = useState("");

  const load = useCallback(() => inWard().then(setRows).catch((e) => setMessage(e.message)), []);
  useEffect(() => { load(); }, [load]);

  async function reset() {
    setAsking(false);
    try {
      await demo.reset();
      await load();
      setMessage("The demo data was restored.");
    } catch (e) { setMessage(e.message); }
  }

  return (
    <section aria-labelledby="demo-data" style={{ background: C.panel, border: `1px solid ${C.border}`, borderRadius: 10, padding: 14, marginBottom: 14 }}>
      <h2 id="demo-data" style={{ fontSize: 15, fontWeight: 700, margin: "0 0 4px" }}>Fictional patients in the wards</h2>
      <p style={{ fontSize: 13, color: C.sub, margin: "0 0 10px" }}>These people are invented. Changes stay in this browser only.</p>
      {rows && (
        <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 13, marginBottom: 12 }}>
          <thead><tr>{["Initials", "Age", "Ward", "Status"].map((h) => <th key={h} scope="col" style={{ ...cell, fontSize: 12, color: C.sub }}>{h}</th>)}</tr></thead>
          <tbody>
            {rows.map((r) => (
              <tr key={r.id}>
                <td style={{ ...cell, fontWeight: 700 }}>{r.initials}</td>
                <td style={cell}>{r.age ?? ageGroup(r.age)} {isPaediatric(r.age) && <Badge tone="purple">Child</Badge>}</td>
                <td style={cell}>{r.ward}</td>
                <td style={cell}><Badge tone={TONES[r.status]}>{r.status}</Badge></td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
      <Button look="secondary" onClick={() => { setMessage(""); setAsking(true); }}>Reset demo data</Button>
      <p role="status" aria-label="Demo data" style={{ fontSize: 13, margin: "10px 0 0", minHeight: 18 }}>{message}</p>
      {asking && <WarningPopup kind="important" title="Reset demo data" details={[["What happens", "Every change made in this browser is removed"], ["Afterwards", "The standard fictional patients are back"]]} onBack={() => setAsking(false)} onConfirm={reset} />}
    </section>
  );
}
