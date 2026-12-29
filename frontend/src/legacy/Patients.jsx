import { useState } from "react";
import Unit from "./Unit";

const fields = [
  ["first_name", "First name", 160], ["surname", "Surname", 160],
  ["national_id", "South African ID number", 13], ["passport_number", "Passport number", 64],
  ["date_of_birth", "Date of birth"], ["estimated_age", "Estimated age (years)"],
  ["sex", "Sex"], ["contact_number", "Contact number", 40],
  ["address", "Residential address", 500], ["kin_name", "Next of kin", 160],
  ["kin_contact", "Next of kin contact", 40],
];

function name(p) {
  return [p.first_name, p.surname].filter(Boolean).join(" ") || "Unknown patient";
}

function PatientForm({ patient, save, busy, cancel }) {
  const [unknown, setUnknown] = useState(patient?.identity_status === "unknown");
  const [dob, setDob] = useState(patient?.date_of_birth || "");
  const [age, setAge] = useState(patient?.estimated_age ?? "");
  const [error, setError] = useState("");

  function submit(event) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    const body = { identity_status: unknown ? "unknown" : "known" };
    for (const [key] of fields) body[key] = form.get(key)?.trim() || null;
    if (!unknown && !body.first_name && !body.surname) {
      setError("Enter at least one name or select Unknown.");
      return;
    }
    setError("");
    if (patient) body.version = patient.version;
    else body.file_number = form.get("file_number").trim();
    if (unknown && patient?.identity_status === "known" &&
        !window.confirm("Changing to unknown will clear the name, ID and passport from this card. Continue?")) return;
    save(body);
  }

  return (
    <form onSubmit={submit} autoComplete="off">
      <h2>{patient ? "Edit patient · " + patient.file_number : "Register a patient"}</h2>
      <p>Copy the issued number from the hospital file. Use fictional details only.</p>
      <fieldset disabled={busy} className="patient-grid">
        <label>Hospital file number *
          <input name="file_number" required pattern="[0-9]{2}/[0-9]+" maxLength={40}
            placeholder="26/234567" title="Two year digits, a slash and the issued digits"
            readOnly={!!patient} defaultValue={patient?.file_number} />
        </label>
        <label>Identity *
          <select value={unknown ? "unknown" : "known"} onChange={e => setUnknown(e.target.value === "unknown")}>
            <option value="known">Known</option>
            <option value="unknown">Unknown</option>
          </select>
        </label>
        {fields.map(([key, label, length], i) => {
          if (unknown && i < 4) return null;
          const value = patient?.[key] ?? "";
          return <label key={key}>{label}
            {key === "sex" ? <select name={key} defaultValue={value}>
              <option value="">Unknown</option><option value="female">Female</option>
              <option value="male">Male</option><option value="other">Other</option>
            </select> : key === "date_of_birth" ?
              <input type="date" name={key} value={dob} disabled={age !== ""}
                onChange={e => setDob(e.target.value)} /> : key === "estimated_age" ?
              <input type="number" min="0" max="130" name={key} value={age} disabled={!!dob}
                onChange={e => setAge(e.target.value)} /> :
              <input name={key} defaultValue={value} maxLength={length}
                pattern={key === "national_id" ? "[0-9]{13}" : undefined}
                title={key === "national_id" ? "Enter 13 digits" : undefined} />}
          </label>;
        })}
      </fieldset>
      <small>Leave unknown values blank. Clear an estimated age before entering a date of birth.</small>
      {error && <p role="alert">{error}</p>}
      <div className="actions">
        <button disabled={busy}>{patient ? "Save changes" : "Register patient"}</button>
        <button disabled={busy} type="button" className="secondary" onClick={cancel}>Cancel</button>
      </div>
    </form>
  );
}

export default function Patients({ hospital, userId, onAccount, close, signOut, startMode }) {
  const [mode, setMode] = useState(startMode);
  const [board, setBoard] = useState({ view: "List", query: "", filter: "", callId: "", stats: false });
  const [patient, setPatient] = useState(null);
  const [query, setQuery] = useState("");
  const [results, setResults] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  function go(next) {
    setMode(next);
    setError("");
  }

  async function request(path, method, body) {
    const response = await fetch("/api/v1/hospitals/" + hospital.hospital_id + "/patients" + path, {
      method, cache: "no-store",
      headers: { "Content-Type": "application/json", "X-Wards-Request": "1" },
      body: body && JSON.stringify(body),
    });
    if ([401, 403].includes(response.status)) {
      window.location.reload();
      return;
    }
    const data = await response.json();
    if (data.detail?.matches) {
      const list = data.detail.matches.map(p => p.file_number + " · " + name(p)).join("\n");
      if (window.confirm("Possible duplicates:\n" + list + "\n\nSave as a separate record? Cancel to review first.")) {
        return request(path, method, { ...body, reviewed_matches: true });
      }
      setError("Nothing saved. Check the possible matches before continuing.");
      return;
    }
    if (!response.ok) {
      setError(typeof data.detail === "string" ? data.detail : "Check the file number, dates and identification fields.");
      return;
    }
    if (data.account.id !== userId) {
      window.location.reload();
      return;
    }
    onAccount(data.account);
    if (data.patient) {
      setPatient(data.patient);
      go("card");
      if (method !== "GET") setResults(null);
    } else setResults(data);
  }

  async function run(...args) {
    setBusy(true);
    setError("");
    try { await request(...args); }
    catch { setError("Unable to confirm the result. Check your connection and search before retrying."); }
    finally { setBusy(false); }
  }

  return (
    <section className="panel access patients">
      <header>
        <strong>{hospital.name}</strong>
        <div className="actions">
          {mode !== "board" && <button disabled={busy} onClick={() => go("board")}>Ward board</button>}
          <button disabled={busy} className="secondary" onClick={close}>Staff home</button>
          <button disabled={busy} onClick={signOut}>Sign out</button>
        </div>
      </header>
      {mode === "board" && <Unit {...{hospital, userId, onAccount, board, setBoard}}
        open={id => run("/" + id, "GET")} search={() => go("search")} />}
      {mode === "search" && <>
        <h2>Find a patient</h2>
        <form onSubmit={e => { e.preventDefault(); setResults(null); run("/search", "POST", { query }); }}>
          <label>First name, surname, complete ID or file number
            <input required autoComplete="off" value={query} maxLength={320}
              onChange={e => { setQuery(e.target.value); setResults(null); }} disabled={busy} />
          </label>
          <div className="actions">
            <button disabled={busy || !query.trim()}>Search</button>
            <button disabled={busy} type="button" className="secondary" onClick={() => go("new")}>Register patient</button>
          </div>
        </form>
        {results && <div aria-live="polite">
          <p>{results.results.length === 0 ? "No matches at this hospital." :
            results.more ? "First 50 results. Refine your search." : "Select a file to open the patient card."}</p>
          {results.results.map(p => <button key={p.id} className="hit" disabled={busy}
            onClick={() => run("/" + p.id, "GET")}>
            <strong>{p.file_number}</strong><span>{name(p)}</span><span>{p.date_of_birth || "DOB unknown"}</span>
          </button>)}
        </div>}
      </>}
      {mode === "card" && <>
        <h2>{name(patient)} · {patient.file_number}</h2>
        <span className="badge">{patient.identity_status === "known" ? "Identified" : "Unknown identity"}</span>
        <details><summary>Patient details</summary>
        <dl className="patient-grid">
          {fields.map(([key, label]) => <div key={key}>
            <dt>{label}</dt><dd>{patient[key] ?? "—"}</dd>
          </div>)}
        </dl></details>
        <div className="actions">
          <button onClick={() => go("edit")}>Edit patient</button>
          <button className="secondary" onClick={() => go("search")}>Back to search</button>
        </div>
        <Unit {...{hospital, patient, userId, onAccount}} />
      </>}
      {["new", "edit"].includes(mode) &&
        <PatientForm patient={mode === "edit" ? patient : null} busy={busy}
          cancel={() => go(mode === "edit" ? "card" : "search")}
          save={body => mode === "edit" ? run("/" + patient.id, "PUT", body) : run("", "POST", body)} />}
      {busy && <p role="status">Working…</p>}
      {error && <p role="alert">{error}</p>}
    </section>
  );
}
