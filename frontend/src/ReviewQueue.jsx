import { useState } from "react";
import { roleLabel } from "./roles";

export default function ReviewQueue({ hospital, busy, setBusy, onAccount }) {
  const [pending, setPending] = useState(null);
  const [message, setMessage] = useState("");

  async function load(applicant, decision) {
    if (applicant) {
      const action = decision === "approved" ? "Approve" : "Reject";
      if (!window.confirm(`${action} ${applicant.name}'s request for the ${roleLabel(applicant.role)} role at ${hospital.name}?`)) return;
    }
    setBusy(true);
    setMessage("");
    try {
      const base = "/api/v1/hospitals/" + hospital.hospital_id + "/requests";
      const result = await fetch(applicant ? base + "/" + applicant.id : base, {
        method: applicant ? "POST" : "GET",
        cache: "no-store",
        headers: { "Content-Type": "application/json", "X-Wards-Request": "1" },
        body: applicant ? JSON.stringify({ decision }) : undefined,
      });
      if (result.status === 401 || result.status === 403) {
        window.location.reload();
        return;
      }
      if (result.status === 409 || result.status === 404) {
        setPending(null);
        setMessage("This request is no longer available. Reload the queue.");
        return;
      }
      if (!result.ok) throw new Error();
      const data = await result.json();
      onAccount(data.account);
      setPending(data.pending);
      if (applicant) setMessage(`Request ${decision} for ${applicant.name}.`);
    } catch {
      setPending(null);
      setMessage("Unable to confirm the current status. Reload the queue.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <section className="queue" aria-label={"Membership requests for " + hospital.name}>
      <button className="secondary" type="button" disabled={busy} onClick={() => load()}>
        {pending ? "Refresh requests" : "Review staff requests"}
      </button>
      <div role="status">
        {message && <p>{message}</p>}
        {pending?.length === 0 && <p>No pending requests.</p>}
      </div>
      {pending?.map(person => (
        <article key={person.id}>
          <div className="request-title"><strong>{person.name}</strong><span className="badge">{roleLabel(person.role)}</span></div>
          <p>{person.email}</p>
          <small>Requested {new Date(person.created_at).toLocaleString("en-ZA")}</small>
          <div className="actions">
            <button type="button" disabled={busy} onClick={() => load(person, "approved")}>Approve</button>
            <button type="button" className="reject" disabled={busy} onClick={() => load(person, "rejected")}>Reject</button>
          </div>
        </article>
      ))}
    </section>
  );
}
