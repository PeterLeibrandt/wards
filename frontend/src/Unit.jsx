import { useEffect, useState } from "react";
import AdmissionForm from "./AdmissionForm";
import Theatre from "./Theatre";
import WardCases from "./WardCases";
import { time, duration, source, place, diagnosis } from "./wardLabels";

function Setup({ data, send }) {
  return <details className="setup">
    <summary>Setup · wards, cubicles and transfer sites</summary>
    {["Ward", "Cubicle", "Transfer site"].map(label => {
      const list = label === "Ward" ? data.wards : label === "Cubicle" ? data.cubicles : data.sites;
      return <form key={label} onSubmit={async event => {
        event.preventDefault();
        const form = event.currentTarget;
        const fields = new FormData(form);
        const path = label === "Ward" ? "/wards" : label === "Cubicle" ?
          "/wards/" + fields.get("ward") + "/cubicles" : "/outreach-sites";
        if (await send(path, { name: fields.get("name") })) form.reset();
      }}>
        <div className="actions">
          {label === "Cubicle" && <label>Ward<select required name="ward" defaultValue="">
            <option value="">Select…</option>
            {data.wards.map(w => <option key={w.id} value={w.id}>{w.name}</option>)}
          </select></label>}
          <label>{label} name<input name="name" required maxLength={120} /></label>
          <button>Add {label.toLowerCase()}</button>
        </div>
        <small>{list.map(item => item.ward_id ? place({cubicle_id:item.id}, data) : item.name).join(", ") || "None configured"}</small>
      </form>;
    })}
  </details>;
}

function Board({ hospital, data, send, open, search, board, setBoard }) {
  const current = data.calls.find(c => !c.ended_at);
  const { filter, callId } = board;
  const change = patch => setBoard(previous => ({ ...previous, ...patch }));
  return <>
    <div className="unit-line">
      <h2>{callId ? "Call register" : "Ward board"}</h2>
      <button onClick={search}>+ Admit patient</button>
    </div>
    <div className="unit-line duty">
      <span>{current ? "On call · " + current.doctor + " since " + time(current.started_at) : "No open call · Admissions are available"}</span>
      {!current && <button className="secondary" onClick={() => send("/calls", {})}>Start my call</button>}
      {current?.can_close && <button className="secondary" onClick={() => {
        if (window.confirm("Close this call? Admissions will stay active.")) send("/calls/" + current.id + "/close", {});
      }}>Close call</button>}
    </div>
    {hospital.is_admin && <Setup data={data} send={send} />}
    <div className="patient-grid">
      <label>Register<select value={callId} onChange={e => change({callId:e.target.value, filter:"", query:""})}>
        <option value="">Active admissions</option>
        {data.calls.map(c => <option key={c.id} value={c.id}>{c.doctor} · {time(c.started_at)} {c.ended_at ? "(closed)" : "(open)"}</option>)}
      </select></label>
      <label>Ward or filter<select value={filter} onChange={e => change({ filter:e.target.value })}>
        <option value="">All locations</option>
        {data.wards.map(w => <option key={w.id} value={w.id}>{w.name}</option>)}
        <option value="outside">Outside orthopaedic cubicles</option>
        <option value="waiting">Awaiting operation</option>
        <option value="booked">Booked for theatre</option>
        <option value="postop">Post-op</option>
      </select></label>
    </div>
    <WardCases {...{data, board, change, open, send}} />
  </>;
}

function Episode({ a, data, edit, send, patient }) {
  const p = a.plan;
  const call = data.calls.find(c => c.id === a.call_id);
  return <article className="episode">
    <div className="unit-line">
      <h3>{a.ended_at ? "Discharged · " + time(a.ended_at) : place(a.stays[0], data)}</h3>
      <span className="badge">{a.stage} · Stay {duration(a.minutes)}</span>
    </div>
    <p>Admitted {time(a.started_at)} by {a.doctor} · {source(a,data)}</p>
    <p>Primary discipline · {a.stays[0].primary_discipline}{call && " · On call: " + call.doctor}</p>
    {(a.referring_doctor || a.referral_reason) && <p>Referral · {[a.referring_doctor,a.referral_reason].filter(Boolean).join(" · ")}</p>}
    {(a.injury_date || a.mechanism) && <p>Injury · {[a.injury_date,a.mechanism].filter(Boolean).join(" · ")}</p>}
    {a.injuries.map(i => <div key={i.id} className="unit-line diagnosis">
      <span>{diagnosis(i)}<small>{[i.classification,i.outcome].filter(Boolean).join(" · ")}</small></span>
      <div className="actions">
        {!a.ended_at && <button className="secondary" onClick={() => edit("Save diagnosis", a, i)}>Edit diagnosis</button>}
        <button className="secondary" onClick={() => edit("Save study fields", a, i)}>Edit study fields</button>
      </div>
    </div>)}
    {!a.ended_at && <button className="secondary" onClick={() => edit("Save diagnosis",a)}>+ Add diagnosis</button>}
    <p><strong>{p.other_reason || p.reason}</strong> · {p.management} · Theatre: {p.theatre}</p>
    {p.awaiting_operation && <p className="waiting">{a.ended_at ? "Operation flag at discharge" : "Awaiting operation"} · {p.proposed_date || "Unscheduled"} {p.delay_reason}</p>}
    {p.initial_management && <p>Initial management · {p.initial_management}</p>}
    {p.procedure && <p>Procedure · {p.procedure}</p>}
    {p.instructions && <p>Instructions · {p.instructions}</p>}
    <Theatre key={a.version} admission={a} send={send} />
    <details>
      <summary>Location history ({a.stays.length})</summary>
      {a.stays.map(s => <p key={s.started_at}>{place(s,data)} · {s.primary_discipline}<small>{time(s.started_at)} – {s.ended_at ? time(s.ended_at) : "Present"}</small></p>)}
    </details>
    <details open={!a.ended_at && a.notes.length > 0}>
      <summary>Inpatient notes ({a.notes.length})</summary>
      {a.notes.map((n,i) => <div key={i}><small>{n.kind} · {n.author} · {time(n.created_at)}</small><p>{n.body}</p></div>)}
    </details>
    {!a.ended_at && <div className="actions">
      {["Add note","Move","Update plan"].map(label => <button key={label} onClick={() => edit(label,a)}>{label}</button>)}
      <button className="reject" onClick={() => {
        if (window.confirm("Discharge file " + patient.file_number + " from " + place(a.stays[0], data) + " now?"))
          send("/admissions/" + a.id + "/close", {version:a.version});
      }}>Discharge</button>
    </div>}
  </article>;
}

export default function Unit({ hospital, patient, open, search, onAccount, userId, board, setBoard }) {
  const [data,setData] = useState(null);
  const [busy,setBusy] = useState(true);
  const [error,setError] = useState("");
  const callId = board?.callId;
  const [form,setForm] = useState(null);
  const [refresh,setRefresh] = useState(0);
  const root = "/api/v1/hospitals/" + hospital.hospital_id;
  const path = patient ? "/patients/" + patient.id + "/admissions" : callId ? "/calls/" + callId : "/ward-board";

  async function api(url, body, signal, method) {
    const result = await fetch(root + url, {
      method: method || (body ? "POST" : "GET"), cache: "no-store", signal,
      headers: { "Content-Type":"application/json", "X-Wards-Request":"1" },
      body: body ? JSON.stringify(body) : undefined,
    });
    if ([401,403].includes(result.status)) {
      window.location.reload();
      throw new Error("Check access");
    }
    const json = await result.json();
    if (!result.ok) {
      const message = typeof json.detail === "string" ? json.detail :
        "Check " + (json.detail?.[0]?.loc?.slice(1).join(" ") || "the required fields and dates") + ".";
      throw new Error(message);
    }
    if (json.account.id !== userId) {
      window.location.reload();
      throw new Error("Session changed");
    }
    onAccount(json.account);
    return json;
  }

  useEffect(() => {
    const controller = new AbortController();
    setBusy(true);
    setError("");
    api(path, undefined, controller.signal).then(setData).catch(e => {
      if (!controller.signal.aborted) { setData(null); setError(e.message); }
    }).finally(() => { if (!controller.signal.aborted) setBusy(false); });
    return () => controller.abort();
  }, [root, path, refresh]);

  async function send(url, body, method) {
    setBusy(true);
    setError("");
    try {
      await api(url,body,undefined,method);
      setForm(null);
      setRefresh(r => r+1);
      return true;
    } catch (e) {
      setError(e.message);
      setBusy(false);
      return false;
    }
  }

  function edit(action, admission, injury) {
    setError("");
    setForm({action,admission,injury});
  }

  function save(body) {
    const {action,admission,injury} = form;
    if (!admission) return send(path,body);
    if (action === "Save diagnosis") {
      const url = "/admissions/" + admission.id + "/injuries";
      return injury ? send(url + "/" + injury.id, body, "PUT") : send(url,body);
    }
    const route = injury ? "injuries/" + injury.id + "/study" :
      {"Add note":"notes","Update plan":"plan","Move":"moves"}[action];
    return send("/admissions/" + admission.id + "/" + route,body);
  }

  return <section className="unit">
    <fieldset disabled={busy}>
      {!form && <button className="secondary refresh" onClick={() => setRefresh(r => r+1)}>Refresh</button>}
      {patient && <h2>Admissions</h2>}
      {data && !patient && <Board {...{data, hospital, send, open, search, board, setBoard}} />}
      {data && patient && (form ?
        <AdmissionForm {...form} data={data} save={save} busy={busy} cancel={() => {setError("");setForm(null);}} /> :
        <>
          {!data.admissions.some(a => !a.ended_at) && <button onClick={() => edit("Admit")}>Admit patient</button>}
          {data.admissions.map(a => <Episode key={a.id} {...{a,data,edit,send,patient}} />)}
        </>)}
    </fieldset>
    {busy && <p role="status">Updating…</p>}
    {error && <p role="alert">{error}</p>}
  </section>;
}
