import { useEffect, useState } from "react";
import Registration from "./Registration";
import ReviewQueue from "./ReviewQueue";
import Patients from "./Patients";
import { isDoctor, roleLabel } from "./roles";

async function auth(action, body, signal) {
  return fetch("/api/v1/auth/" + action, {
    method: action === "me" ? "GET" : "POST",
    cache: "no-store",
    headers: { "X-Wards-Request": "1", "Content-Type": "application/json" },
    body: body && JSON.stringify(body),
    signal,
  });
}

export default function StaffAccess() {
  const [account, setAccount] = useState(null);
  const [hospitalId, setHospitalId] = useState(null);
  const [startMode, setStartMode] = useState("search");
  const [registering, setRegistering] = useState(false);
  const [busy, setBusy] = useState(true);
  const [message, setMessage] = useState("");

  useEffect(() => {
    const controller = new AbortController();
    async function restore() {
      try {
        const result = await auth("me", null, controller.signal);
        if (result.ok) setAccount(await result.json());
        else if (result.status !== 401) throw new Error();
      } catch {
        if (!controller.signal.aborted) setMessage("Unable to check your session. Try again.");
      } finally {
        if (!controller.signal.aborted) setBusy(false);
      }
    }
    restore();
    return () => controller.abort();
  }, []);

  useEffect(() => {
    if (!account) return;
    // No background polling. An idle page must not extend its own session.
    const deadline = Date.now() + account.expires_in * 1000;
    function expire() {
      if (Date.now() >= deadline) {
        setHospitalId(null);
        setAccount(null);
        setMessage("Session expired. Sign in again.");
      }
    }
    const timer = setTimeout(expire, account.expires_in * 1000);
    window.addEventListener("focus", expire);
    return () => {
      clearTimeout(timer);
      window.removeEventListener("focus", expire);
    };
  }, [account]);

  async function submit(event) {
    event.preventDefault();
    const form = event.currentTarget;
    const credentials = account ? undefined : Object.fromEntries(new FormData(form));
    if (!account) form.reset();
    setHospitalId(null);
    setBusy(true);
    setMessage("");
    try {
      const result = await auth(account ? "logout" : "login", credentials);
      if (result.ok) setAccount(account ? null : await result.json());
      else if (!account && [401, 422].includes(result.status)) setMessage("Check your email and password.");
      else if (!account && result.status === 429) setMessage("Too many attempts. Wait 15 minutes, then try again.");
      else throw new Error();
    } catch {
      setMessage(account ? "Sign-out could not be confirmed. Try again." : "Sign-in unavailable. Try again.");
    } finally {
      setBusy(false);
    }
  }

  const hospital = account?.memberships.find(m => m.hospital_id === hospitalId && isDoctor(m.role));
  if (hospital) return <Patients hospital={hospital} userId={account.id} startMode={startMode}
    onAccount={next => setAccount(previous => previous?.id === next.id ? next : previous)}
    close={() => setHospitalId(null)} signOut={submit} />;

  if (registering) return <Registration onClose={notice => {
    setMessage(notice);
    setRegistering(false);
  }} />;

  return (
    <form className="panel access" onSubmit={submit} aria-busy={busy}>
      <h2>{account ? account.name : "Staff sign-in"}</h2>
      {account ? <>
        <p>{account.email}</p>
        {account.memberships.map(m => (
          <div key={m.hospital_id}>
            <div className="row">
              <span>{m.name}</span><strong className="good">{roleLabel(m.role)}{m.is_admin && " · Administrator"}</strong>
            </div>
            {isDoctor(m.role) && <div className="actions">
              <button type="button" disabled={busy} onClick={() => {
                setStartMode("board"); setHospitalId(m.hospital_id);
              }}>Ward board</button>
              <button type="button" disabled={busy} className="secondary" onClick={() => {
                setStartMode("search"); setHospitalId(m.hospital_id);
              }}>Patient files</button>
            </div>}
            {m.is_admin && <ReviewQueue hospital={m} busy={busy} setBusy={setBusy}
              onAccount={next => setAccount(previous => previous?.id === next.id ? next : previous)} />}
          </div>
        ))}
        {account.requests?.map(m => (
          <div className="row" key={m.hospital_id}>
            <span>{m.name} · {roleLabel(m.role)}</span><strong>{m.status === "pending" ? "Awaiting approval" : m.status}</strong>
          </div>
        ))}
        {!account.memberships.length && <p>No approved hospital access. Refresh this page to check for changes.</p>}
      </> : <>
        <label>Email address<input name="email" type="email" autoComplete="username" required /></label>
        <label>Password<input name="password" type="password" maxLength={128} autoComplete="current-password" required /></label>
      </>}
      {message && <p role="status">{message}</p>}
      <div className="actions">
        <button disabled={busy}>{busy ? "Please wait…" : account ? "Sign out" : "Sign in"}</button>
        {!account && <button type="button" disabled={busy} className="secondary"
          onClick={() => setRegistering(true)}>Register as staff</button>}
      </div>
      <small>Sessions end after 15 minutes of inactivity or 12 hours total.</small>
    </form>
  );
}
