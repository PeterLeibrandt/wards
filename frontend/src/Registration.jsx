import { useEffect, useState } from "react";
import { REGISTRATION_ROLES } from "./roles";

export default function Registration({ onClose }) {
  const [hospitals, setHospitals] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    const controller = new AbortController();
    fetch("/api/v1/auth/hospitals", { signal: controller.signal })
      .then(result => {
        if (!result.ok) throw new Error();
        return result.json();
      })
      .then(setHospitals)
      .catch(() => {
        if (!controller.signal.aborted) setError("Could not load hospitals. Reopen registration to retry.");
      });
    return () => controller.abort();
  }, []);

  async function submit(event) {
    event.preventDefault();
    const fields = Object.fromEntries(new FormData(event.currentTarget));
    setBusy(true);
    setError("");
    try {
      const result = await fetch("/api/v1/auth/register", {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-Wards-Request": "1" },
        body: JSON.stringify(fields),
      });
      if (result.ok) {
        onClose("New accounts require administrator approval. Sign in to check your status. Existing accounts are unchanged.");
      } else if (result.status === 422) {
        setError("Check your name, email and password length.");
      } else if (result.status === 404) {
        setError("That hospital is unavailable. Reopen registration to update the list.");
      } else if (result.status === 429) {
        setError("Too many requests. Please try again in an hour.");
      } else throw new Error();
    } catch {
      setError("Could not confirm your request. Please try again.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <form className="panel access" onSubmit={submit}>
      <h2>Request hospital access</h2>
      <p>New staff accounts only. Use fictional details for this demo.</p>
      <label>Full name<input name="name" required maxLength={160} autoComplete="name" /></label>
      <label>Email address<input name="email" type="email" required autoComplete="email" /></label>
      <label>Hospital
        <select name="hospital_id" required defaultValue="">
          <option value="" disabled>{hospitals ? "Choose a hospital" : "Loading hospitals…"}</option>
          {hospitals?.map(h => <option key={h.id} value={h.id}>{h.name}</option>)}
        </select>
      </label>
      {hospitals?.length === 0 && <p>No hospitals are accepting requests.</p>}
      <label>Requested role
        <select name="role" required defaultValue="">
          <option value="" disabled>Choose your role</option>
          {REGISTRATION_ROLES.map(([value, label]) => <option key={value} value={value}>{label}</option>)}
        </select>
      </label>
      <label>Password (15–128 characters)
        <input name="password" required type="password" minLength={15} maxLength={128} autoComplete="new-password" />
      </label>
      {error && <p role="alert">{error}</p>}
      <div className="actions">
        <button disabled={busy || !hospitals?.length}>{busy ? "Submitting…" : "Submit request"}</button>
        <button className="secondary" type="button" disabled={busy} onClick={() => onClose("")}>Back to sign-in</button>
      </div>
    </form>
  );
}
