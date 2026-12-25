import { useState } from "react";

function Options({ values }) {
  return values.map(v => <option key={v}>{v}</option>);
}

function Field({ label, name, value, type = "text", limit = 120, required = false }) {
  return <label>{label}<input name={name} type={type} maxLength={limit} required={required}
    defaultValue={value ?? ""} /></label>;
}

function Choice({ label, name, values, value, onChange }) {
  return <label>{label}<select name={name} defaultValue={value ?? ""} required
    onChange={event => onChange?.(event.target.value)}>
    <option value="" disabled>Select…</option><Options values={values} />
  </select></label>;
}

function Text({ label, name, value }) {
  return <label>{label}<textarea rows={2} maxLength={2000} name={name} defaultValue={value || ""} /></label>;
}

function Placement({ data, current }) {
  const [place, setPlace] = useState("");
  const [ward, setWard] = useState("");
  return <>
    <h3>Current placement</h3>
    <div className="patient-grid">
      <Choice label="Physical location" name="location" values={["Casualty", "Awaiting bed", "Other ward", "Department", "Cubicle"]} onChange={setPlace} />
      <Field label="Primary treating discipline" name="primary_discipline" required value={current?.primary_discipline || "Orthopaedics"} />
      {place === "Cubicle" && <>
        <label>Ward<select value={ward} required onChange={e => setWard(e.target.value)}>
          <option value="">Select ward…</option>
          {data.wards.map(w => <option value={w.id} key={w.id}>{w.name}</option>)}
        </select></label>
        <label>Cubicle<select key={ward} name="cubicle_id" required defaultValue="">
          <option value="">Select cubicle…</option>
          {data.cubicles.filter(c => c.ward_id === ward).map(c => <option key={c.id} value={c.id}>{c.name}</option>)}
        </select></label>
        {ward && !data.cubicles.some(c => c.ward_id === ward) && <small>Ask an administrator to add cubicles in Ward board → Setup.</small>}
      </>}
      {["Department", "Other ward", "Awaiting bed"].includes(place) &&
        <Field name="details" label={place === "Awaiting bed" ? "Where waiting (optional)" : "Ward or department"} required={place !== "Awaiting bed"} />}
    </div>
  </>;
}

function Plan({ plan = {} }) {
  const [reason, setReason] = useState(plan.reason);
  const [waiting, setWaiting] = useState(plan.awaiting_operation || false);
  return <>
    <h3>Reason and management</h3>
    <div className="patient-grid">
      <Choice label="Reason for admission" name="reason" value={plan.reason} onChange={setReason}
        values={["Treating sepsis", "Conservative management", "Surgical management", "Other"]} />
      {reason === "Other" && <Field name="other_reason" label="Specify reason" value={plan.other_reason} required />}
      <Choice label="Management" name="management" value={plan.management || "Undecided"} values={["Operative", "Non-operative", "Undecided"]} />
      <Choice label="Theatre required" name="theatre" value={plan.theatre || "Undecided"} values={["Yes", "No", "Undecided"]} />
      <Field name="procedure" label="Planned procedure" value={plan.procedure} limit={2000} />
      <Text name="initial_management" label="Initial management" value={plan.initial_management} />
      <Text name="instructions" label="Additional instructions" value={plan.instructions} />
    </div>
    {reason === "Surgical management" && <>
      <label className="tick"><input type="checkbox" name="awaiting_operation" checked={waiting}
        onChange={e => setWaiting(e.target.checked)} /> Awaiting operation</label>
      {waiting && <div className="patient-grid">
        <Field name="proposed_date" label="Proposed operation date" type="date" value={plan.proposed_date} />
        <Text name="delay_reason" label="Delay reason" value={plan.delay_reason} />
      </div>}
    </>}
  </>;
}

function Study({ injury, prefix = "" }) {
  return <div className="patient-grid">
    <Field name={prefix+"classification"} label="AO/OTA classification" value={injury?.classification} />
    <Text name={prefix+"outcome"} label="Follow-up outcome" value={injury?.outcome} />
  </div>;
}

const longBones = ["Humerus", "Radius", "Ulna", "Femur", "Tibia", "Fibula"];
const injuryKeys = "category side region fracture_type bone position gustilo diagnosis classification outcome";

function Diagnosis({ index, injury = {} }) {
  const [category, setCategory] = useState(injury.category || "");
  const [bone, setBone] = useState(injury.bone || "");
  const [type, setType] = useState(injury.fracture_type || "Unknown");
  const prefix = index + "_";
  return <div className="diagnosis">
    <h3>{injury.id ? "Edit diagnosis" : "Diagnosis " + (index + 1)}</h3>
    <div className="patient-grid">
      <Choice label="Category" name={prefix+"category"} onChange={setCategory} value={injury.category}
        values={["Fracture", "Dislocation", "Soft tissue", "Infection", "Degenerative", "Other"]} />
      <Choice label="Side" name={prefix+"side"} value={injury.side || "Unknown"} values={["Left","Right","Bilateral","Not applicable","Unknown"]} />
      {category === "Fracture" && <>
        <label>Bone<select name={prefix+"bone"} value={bone} onChange={e => setBone(e.target.value)}>
          <option value="">Not recorded</option>
          <Options values={[...longBones, "Clavicle","Pelvis","Ankle (malleolar)","Hand / metacarpal","Foot / metatarsal","Spine","Other bone"]} />
        </select></label>
        {longBones.includes(bone) && <label>Position<select name={prefix+"position"} defaultValue={injury.position || ""}>
          <option value="">Not recorded</option><Options values={["Proximal","Shaft","Distal"]} />
        </select></label>}
        <Choice label="Fracture type" name={prefix+"fracture_type"} value={type} onChange={setType} values={["Open","Closed","Unknown"]} />
        {type === "Open" && <label>Gustilo grade<select name={prefix+"gustilo"} defaultValue={injury.gustilo || ""}>
          <option value="">Not recorded</option><Options values={["I","II","IIIA","IIIB","IIIC","Not graded"]} />
        </select></label>}
      </>}
      <label>{category === "Fracture" && bone === "Other bone" ? "Specify bone" : "Anatomical region"}
        <input name={prefix+"region"} maxLength={120} defaultValue={injury.region || ""}
          required={category === "Fracture" && bone === "Other bone"} list={prefix+"regions"} />
        <datalist id={prefix+"regions"}><option>Upper limb</option><option>Lower limb</option></datalist>
      </label>
      <Text label="Diagnosis note" name={prefix+"diagnosis"} value={injury.diagnosis} />
    </div>
    <details><summary>Optional study fields</summary><Study prefix={prefix} injury={injury} /></details>
  </div>;
}

export default function AdmissionForm({ data, action, admission, injury, save, cancel, busy }) {
  const [source, setSource] = useState("");
  const [count, setCount] = useState(1);
  const isNew = action === "Admit";
  function submit(event) {
    event.preventDefault();
    const fields = new FormData(event.currentTarget);
    function pick(keys, prefix = "") {
      const result = {};
      for (const key of keys.split(" ")) {
        const value = fields.get(prefix + key)?.trim();
        if (value) result[key] = value;
      }
      return result;
    }
    const body = isNew ? {} : { version: admission.version };
    if (isNew) {
      Object.assign(body, pick("source site_id department referring_doctor referral_reason injury_date mechanism"));
      if (fields.get("started_at")) body.started_at = fields.get("started_at") + ":00+02:00";
      body.injuries = Array.from({ length: count }, (_, i) =>
        pick(injuryKeys, i + "_"));
    }
    if (isNew || action === "Move") body.placement = pick("location primary_discipline cubicle_id details");
    if (isNew || action === "Update plan") {
      body.plan = pick("reason other_reason management theatre procedure initial_management instructions proposed_date delay_reason");
      body.plan.awaiting_operation = fields.has("awaiting_operation");
    }
    if (action === "Add note") Object.assign(body, pick("kind body"));
    if (action === "Save study fields") Object.assign(body, pick("classification outcome"));
    if (action === "Save diagnosis") body.injury = pick(injuryKeys,"0_");
    save(body);
  }
  return <form onSubmit={submit} className="unit-form" autoComplete="off">
    <fieldset disabled={busy}>
      {isNew && <>
        <h3>Admission details</h3>
        <div className="patient-grid">
          <Field label="Admission time · SAST (blank for now)" name="started_at" type="datetime-local" />
          <Choice label="Admission source" name="source" onChange={setSource}
            values={["Casualty","Orthopaedic OPD","Other hospital","Internal","Elective"]} />
          {source === "Internal" && <Field label="Referring ward or department" name="department" required />}
          {source === "Other hospital" && <label>Transfer hospital<select name="site_id" required defaultValue="">
            <option value="">Select hospital…</option>
            {data.sites.map(site => <option key={site.id} value={site.id}>{site.name}</option>)}
          </select>{!data.sites.length && <small>Ask an administrator to add transfer sites in Ward board → Setup.</small>}</label>}
          <Field label="Referring doctor" name="referring_doctor" />
          <Field label="Referral reason" name="referral_reason" limit={2000} />
          <Field label="Date of injury" type="date" name="injury_date" />
          <label>Mechanism of injury<input name="mechanism" list="mechanisms" maxLength={2000} />
            <datalist id="mechanisms"><Options values={["Fall","Road traffic accident","Direct blow / trauma",
              "Sports injury","Assault","Penetrating injury","Other","Unspecified"]} /></datalist>
          </label>
        </div>
        {Array.from({ length: count }, (_, i) => <Diagnosis key={i} index={i} />)}
        <div className="actions">
          <button type="button" className="secondary" disabled={count >= 50} onClick={() => setCount(count+1)}>+ Add diagnosis</button>
          {count > 1 && <button type="button" className="secondary" onClick={() => setCount(count-1)}>Remove last</button>}
        </div>
      </>}
      {(isNew || action === "Update plan") && <Plan plan={admission?.plan} />}
      {(isNew || action === "Move") && <Placement data={data} current={admission?.stays[0]} />}
      {action === "Add note" && <>
        <Choice label="Note type" name="kind" values={["Consultation", "Progress"]} />
        <label>Inpatient note<textarea required name="body" rows={5} maxLength={2000} /></label>
      </>}
      {action === "Save study fields" && <Study injury={injury} />}
      {action === "Save diagnosis" && <Diagnosis index={0} injury={injury} />}
      <div className="actions">
        <button>{action}</button><button type="button" className="secondary" onClick={cancel}>Cancel</button>
      </div>
    </fieldset>
  </form>;
}
