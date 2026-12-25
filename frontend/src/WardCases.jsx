import { useState } from "react";
import { time, duration, source, place, diagnosis } from "./wardLabels";
import "./wardCases.css";

const stages = ["Under care", "Awaiting procedure", "Booked for theatre", "Post-op", "Discharged"];

function stage(a) {
  if (a.stage) return a.stage;
  if (a.ended_at) return "Discharged";
  return a.plan.awaiting_operation ? "Awaiting procedure" : "Under care";
}

function describe(a, data) {
  const person = [a.patient.first_name, a.patient.surname].filter(Boolean);
  const name = person.join(" ") || "Unknown patient";
  const initials = person.flatMap(part => part.split(/\s+/)).map(part => part[0]).join("");
  const location = place(a.stays[0], data);
  const diagnoses = a.injuries.map(diagnosis).join(" / ");
  const origin = source(a, data);
  const reason = a.plan.other_reason || a.plan.reason;
  const terms = [name, initials, a.patient.file_number, location, diagnoses, a.doctor, origin,
    a.stays[0].primary_discipline, reason, a.plan.procedure,
    ...(a.bookings || []).flatMap(b => [b.procedure, b.surgeon, b.status])].join(" ").toLowerCase();
  return { a, name, location, diagnoses, origin, reason, terms, status: stage(a) };
}

function groupsFor(rows, data, board) {
  if (board.view === "Stage") {
    return stages.filter(label => label !== "Discharged" || board.callId)
      .map(label => ({ id: label, label, rows: rows.filter(r => r.status === label) }));
  }
  const groups = new Map();
  const selected = data.wards.find(w => w.id === board.filter);
  for (const c of data.cubicles) {
    if (board.filter === "outside" || (selected && selected.id !== c.ward_id)) continue;
    const ward = data.wards.find(w => w.id === c.ward_id);
    groups.set(c.id, { id:c.id, label:selected ? c.name : ward.name + " · " + c.name, rows:[] });
  }
  for (const row of rows) {
    const stay = row.a.stays[0];
    const key = stay.cubicle_id || stay.location;
    if (!groups.has(key)) groups.set(key, { id:key, label:stay.location, rows:[] });
    groups.get(key).rows.push(row);
  }
  return [...groups.values()];
}

function QuickMove({ a, data, send, location }) {
  const stay = a.stays[0];
  if (a.ended_at || !data.cubicles.some(c => c.id !== stay.cubicle_id)) return null;

  async function move(event) {
    const cubicle_id = event.target.value;
    event.target.value = "";
    if (!cubicle_id) return;
    const destination = place({ cubicle_id }, data);
    if (!window.confirm("Move file " + a.patient.file_number + " from " + location + " to " +
      destination + "? Primary discipline remains " + stay.primary_discipline + ".")) return;
    await send("/admissions/" + a.id + "/moves", {
      version:a.version,
      placement:{location:"Cubicle", cubicle_id, primary_discipline:stay.primary_discipline},
    });
  }

  return <select aria-label={"Move file " + a.patient.file_number + " to cubicle"} defaultValue="" onChange={move}>
    <option value="">Move to cubicle…</option>
    {data.wards.map(ward => {
      const options = data.cubicles.filter(c => c.ward_id === ward.id && c.id !== stay.cubicle_id);
      return options.length ? <optgroup key={ward.id} label={ward.name}>
        {options.map(c => <option key={c.id} value={c.id}>{c.name}</option>)}
      </optgroup> : null;
    })}
  </select>;
}

function Case({ row, data, open, send, list }) {
  const { a, name, location, diagnoses, origin, reason, status } = row;
  const waiting = status === "Awaiting procedure" && a.plan.awaiting_operation;
  const details = <>
    <span className="case-name"><strong>{name}</strong>
      <small>{a.patient.file_number} · {a.ended_at ? "Discharged" : duration(a.minutes)}</small>
      {list && !a.ended_at && <small>{status}</small>}</span>
    <span>{location}<small>Primary · {a.stays[0].primary_discipline}</small></span>
    <span>{diagnoses}<small>{reason}</small>
      {a.bookings?.filter(b => ["Booked","Postponed"].includes(b.status)).map(b =>
        <small key={b.id}>{b.status} · {b.procedure} · {b.status === "Booked" ? b.scheduled_date : "Date pending"}</small>)}
      {waiting && <small className="waiting">Awaiting operation · {a.plan.proposed_date ?
        "Proposed " + a.plan.proposed_date : "Unscheduled"} {a.plan.delay_reason}</small>}</span>
    <span>{a.doctor}<small>{origin} · {time(a.started_at)}</small></span>
  </>;
  if (list) return <button className="board-row" onClick={() => open(a.patient.id)}>{details}</button>;
  return <article className="ward-case">
    <button className="open-case" type="button" onClick={() => open(a.patient.id)}>
      <span className="case-status" data-stage={status}>{status}</span>
      {details}
      {a.plan.procedure && <span>Planned · {a.plan.procedure}</span>}
      <span className="case-link">Open patient card →</span>
    </button>
    <QuickMove {...{a, data, location, send}} />
  </article>;
}

function Metrics({ rows }) {
  const active = rows.filter(r => !r.a.ended_at);
  const metrics = [
    ["Active admissions", active.length],
    ["Awaiting procedure", active.filter(r => r.status === "Awaiting procedure").length],
    ["Booked for theatre", active.filter(r => r.status === "Booked for theatre").length],
    ["Post-op", active.filter(r => r.status === "Post-op").length],
    ["Awaiting bed", active.filter(r => r.a.stays[0].location === "Awaiting bed").length],
    ["Mean stay so far", active.length ?
      duration(Math.round(active.reduce((sum,r) => sum+r.a.minutes,0) / active.length)) : "—"],
  ];
  return <dl className="ward-metrics" aria-label="Active admissions in these results">
    {metrics.map(([label, value]) => <div key={label}><dt>{label}</dt><dd>{value}</dd></div>)}
  </dl>;
}

function Schedule({ rows, open }) {
  const [day, setDay] = useState("");
  const active = rows.filter(r => !r.a.ended_at);
  const booked = active.flatMap(row => (row.a.bookings || [])
    .filter(b => b.status === "Booked" && (!day || b.scheduled_date === day))
    .map(b => ({ row, b }))).sort((x,y) => x.b.scheduled_date.localeCompare(y.b.scheduled_date));
  const backlog = active.flatMap(row => {
    const delayed = (row.a.bookings || []).filter(b => b.status === "Postponed").map(b => ({row,b}));
    if (row.a.plan.awaiting_operation) delayed.push({row, b:null});
    return delayed;
  });
  return <section className="schedule">
    <label>Booked date (SAST) · leave blank for all dates
      <input type="date" value={day} onChange={e => setDay(e.target.value)} />
    </label>
    <h3>Booked procedures · {booked.length}</h3>
    {!booked.length && <span>No bookings match this selection.</span>}
    {booked.map(({row,b}) => <button key={b.id} onClick={() => open(row.a.patient.id)}>
      <span>{b.scheduled_date}<small>{b.urgency}</small></span>
      <span>{row.name}<small>{row.a.patient.file_number} · {row.location}</small></span>
      <span>{b.procedure}</span><span>{b.surgeon || "Surgeon to confirm"}</span>
    </button>)}
    <h3>Awaiting a date · {backlog.length}</h3>
    {!backlog.length && <span>No pending procedures in these results.</span>}
    {backlog.map(({row,b}) => <button key={b?.id || row.a.id} onClick={() => open(row.a.patient.id)}>
      <span>{b ? "Postponed" : "Awaiting"}<small>{b ? "Previously " + b.scheduled_date :
        row.a.plan.proposed_date && "Proposed " + row.a.plan.proposed_date}</small></span>
      <span>{row.name}<small>{row.a.patient.file_number} · {row.location}</small></span>
      <span>{b?.procedure || row.a.plan.procedure || row.diagnoses}</span>
      <span>{b ? b.delay_reason : row.a.plan.delay_reason}</span>
    </button>)}
  </section>;
}

export default function WardCases({ data, board, change, open, send }) {
  const { filter, query, view, stats } = board;
  const words = query.toLowerCase().trim().split(/\s+/);
  const rows = data.admissions.map(a => describe(a,data)).filter(row => {
    if (!words.every(word => row.terms.includes(word))) return false;
    const cubicle = row.a.stays[0].cubicle_id;
    if (filter === "waiting") return row.status === "Awaiting procedure";
    if (filter === "booked") return row.status === "Booked for theatre";
    if (filter === "postop") return row.status === "Post-op";
    if (filter === "outside") return !cubicle;
    return !filter || data.cubicles.some(c => c.ward_id === filter && c.id === cubicle);
  });
  const render = row => <Case key={row.a.id} list={view === "List"} {...{row, data, open, send}} />;
  return <div className="ward-cases">
    <div className="case-tools">
      <input type="search" value={query} autoComplete="off" aria-label="Search this register"
        placeholder="Search file, name, initials, diagnosis or location" onChange={e => change({query:e.target.value})} />
      <div className="case-tabs" role="group" aria-label="Board layout">
        {["List", "Stage", "Cubicle", "Theatre"].map(layout => <button key={layout} type="button"
          aria-pressed={view === layout} onClick={() => change({view:layout})}>{layout}</button>)}
      </div>
      <button type="button" aria-expanded={stats} onClick={() => change({stats:!stats})}>Stats</button>
    </div>
    <div className="case-count">
      <span role="status">{rows.length} of {data.admissions.length} admissions · Times in SAST</span>
      {(filter || query) && <button type="button" onClick={() => change({query:"",filter:""})}>Clear filters</button>}
    </div>
    {stats && <Metrics rows={rows} />}
    {!rows.length && <p>{filter || query ? "No admissions match these filters." : "No admissions in this register."}</p>}
    {view === "Theatre" ? <Schedule rows={rows} open={open} /> : view === "List" ? rows.map(render) :
      <div className="case-columns">
        {groupsFor(rows, data, board).map(group => <section key={group.id} className="case-column">
          <h3>{group.label}<span>{group.rows.length}</span></h3>
          {group.rows.length ? group.rows.map(render) : <small>No cases</small>}
        </section>)}
      </div>}
  </div>;
}
