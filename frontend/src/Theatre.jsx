import { useState } from "react";
import { time } from "./wardLabels";
import "./theatre.css";

const reasons = ["Time constraint", "Emergency case took priority", "Patient unavailable", "Patient refused",
  "Medical reason", "No anaesthetic availability", "Surgeon unavailable", "Equipment unavailable",
  "Theatre unavailable", "Bed unavailable", "No blood/products", "Patient not adequately prepared", "Other"];

const labels = {
  book: "Book theatre", reschedule: "Confirm date", complete: "Complete procedure",
  cancel: "Cancel booking", postpone: "Postpone",
};

function Outcome({ booking }) {
  const d = booking.details;
  if (!d) return null;
  if (d.reason) return <p>{[d.reason,d.explanation].filter(Boolean).join(" · ")}</p>;
  if (!d.performed) return null;
  const facts = [
    ["Performed",d.performed], ["Started",time(d.started_at)], ["Finished",time(d.finished_at)],
    ["Assistant",d.assistant], ["Room",d.room], ["Anaesthesia",d.anaesthesia], ["ASA",d.asa],
    ["Antibiotic prophylaxis",d.antibiotic], ["Blood loss (ml)",d.blood_loss_ml],
    ["Complication",d.complication], ["Supplier",d.supplier], ["Implant",d.implant], ["Operative note",d.operative_note],
  ];
  return <dl className="operation-facts">{facts.filter(([,v]) => v != null).map(([label,value]) =>
    <div key={label}><dt>{label}</dt><dd>{value}</dd></div>)}</dl>;
}

function ProcedureForm({ admission, selection, send, close }) {
  const { action, booking } = selection;
  const [reason, setReason] = useState("");
  const final = action === "complete" || action === "cancel";
  const isBooking = action === "book";
  const isCompletion = action === "complete";

  async function submit(event) {
    event.preventDefault();
    const fields = Object.fromEntries(Array.from(new FormData(event.currentTarget),
      ([key,value]) => [key,value.trim()]).filter(([,value]) => value !== ""));
    if (final && !window.confirm(labels[action] + " for " + booking.procedure + " on file " +
        admission.patient.file_number + "? This decision will be locked.")) return;
    if (isCompletion) {
      for (const key of ["started_at","finished_at"]) fields[key] += ":00+02:00";
    }
    const path = "/admissions/" + admission.id + "/theatre";
    await send(booking ? path + "/" + booking.id : path,
      { version:admission.version, ...fields, ...(booking && {action}) });
  }

  return <form onSubmit={submit} autoComplete="off" className="procedure-form">
    <h4>{labels[action]}{booking && " · " + booking.procedure}</h4>
    <div className="patient-grid">
      {(isBooking || action === "reschedule") && <label>Theatre date *
        <input type="date" required name="scheduled_date" defaultValue={booking?.scheduled_date || admission.plan.proposed_date || ""} />
      </label>}
      {isBooking && <>
        <label>Planned procedure *<input name="procedure" required maxLength={2000} defaultValue={admission.plan.procedure || ""} /></label>
        <label>Urgency<select name="urgency"><option>Elective</option><option>Emergency</option></select></label>
      </>}
      {(isBooking || isCompletion) && <>
        <label>{isCompletion ? "Operating surgeon *" : "Surgeon (if known)"}
          <input name="surgeon" required={isCompletion} maxLength={120} defaultValue={booking?.surgeon || ""} /></label>
        <label>Consultant or supervisor<input name="consultant" maxLength={120} defaultValue={booking?.consultant || ""} /></label>
      </>}
      {isCompletion && <>
        <label>Procedure performed *<input name="performed" required maxLength={2000} defaultValue={booking.procedure} /></label>
        <label>Assistant<input name="assistant" maxLength={120} /></label>
        <label>Actual start · SAST *<input type="datetime-local" name="started_at" required /></label>
        <label>Actual finish · SAST *<input type="datetime-local" name="finished_at" required /></label>
      </>}
      {["postpone","cancel"].includes(action) && <>
        <label>Reason *<select name="reason" required value={reason} onChange={e => setReason(e.target.value)}>
          <option value="">Choose reason…</option>{reasons.map(r => <option key={r}>{r}</option>)}
        </select></label>
        <label>Explanation {reason === "Other" && "*"}<textarea name="explanation" maxLength={2000} required={reason === "Other"} /></label>
      </>}
    </div>
    {isCompletion && <details>
      <summary>Optional operative details</summary>
      <div className="patient-grid">
        <label>Theatre room<input name="room" maxLength={120} /></label>
        <label>Anaesthesia<input name="anaesthesia" maxLength={120} list="anaesthesia-types" />
          <datalist id="anaesthesia-types">{["General","Spinal","Regional block","Local","Sedation","Other"].map(t =>
            <option key={t}>{t}</option>)}</datalist></label>
        <label>ASA<select name="asa"><option value="">Not recorded</option>
          {["I","II","III","IV","V"].map(t => <option key={t}>{t}</option>)}</select></label>
        <label>Antibiotic prophylaxis<input name="antibiotic" maxLength={120} /></label>
        <label>Blood loss (ml)<input type="number" min="0" name="blood_loss_ml" /></label>
        <label>Complication<input name="complication" maxLength={2000} /></label>
        <label>Implant supplier<input name="supplier" maxLength={120} /></label>
        <label>Implant description<input name="implant" maxLength={2000} /></label>
      </div>
      <label>Operative note<textarea name="operative_note" maxLength={2000} /></label>
    </details>}
    {final && <small>Confirmation permanently locks this booking. Rebooking requires a new entry.</small>}
    <div className="actions">
      <button className={action === "cancel" ? "reject" : ""}>{labels[action]}</button>
      <button type="button" className="secondary" onClick={close}>Discard changes</button>
    </div>
  </form>;
}

export default function Theatre({ admission, send }) {
  const [selection,setSelection] = useState(null);
  const bookings = admission.bookings || [];
  return <section className="theatre">
    <div className="unit-line">
      <h3>Theatre · {bookings.length}</h3>
      {!admission.ended_at && !selection && <button onClick={() => setSelection({action:"book"})}>+ New booking</button>}
    </div>
    {!bookings.length && !selection && <small>No theatre bookings recorded.</small>}
    {bookings.map(b => <article key={b.id} className="booking">
      <div className="unit-line"><strong>{b.procedure}</strong><span className="case-status" data-stage={b.status}>{b.status}</span></div>
      <p>{b.scheduled_date} · {b.urgency} · {b.surgeon || "Surgeon to confirm"}{b.consultant && " · Supervisor " + b.consultant}</p>
      <Outcome booking={b} />
      {!selection && !admission.ended_at && ["Booked","Postponed"].includes(b.status) &&
        <div className="actions">
          {b.status === "Booked" && <button onClick={() => setSelection({action:"complete",booking:b})}>Record operation</button>}
          <button className="secondary" onClick={() => setSelection({action:"reschedule",booking:b})}>
            {b.status === "Booked" ? "Change date" : "Rebook"}</button>
          {b.status === "Booked" && <button className="secondary" onClick={() => setSelection({action:"postpone",booking:b})}>Postpone</button>}
          <button className="reject" onClick={() => setSelection({action:"cancel",booking:b})}>Cancel booking</button>
        </div>}
    </article>)}
    {selection && <ProcedureForm {...{selection,admission,send}} close={() => setSelection(null)} />}
    {!!admission.theatre_history?.length && <details>
      <summary>Booking history · {admission.theatre_history.length} entries</summary>
      {admission.theatre_history.map(b => <p key={b.version}>
        <strong>{b.status} · {b.procedure}</strong> · {b.scheduled_date}
        {b.details.reason && " · " + b.details.reason}{b.details.explanation && " · " + b.details.explanation}
        <small>{time(b.recorded_at)} · {b.recorded_by}</small>
      </p>)}
    </details>}
  </section>;
}
