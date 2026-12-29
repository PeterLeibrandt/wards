import { useEffect, useState } from "react";
import StaffAccess from "./StaffAccess";

async function checkEndpoint(path, signal) {
  const response = await fetch(path, { signal });
  return { ok: response.ok, data: await response.json() };
}

export default function App() {
  const [status, setStatus] = useState({ api: "Checking…", database: "Checking…" });
  const [checking, setChecking] = useState(true);
  const [attempt, setAttempt] = useState(0);

  useEffect(() => {
    const controller = new AbortController();
    setChecking(true);
    setStatus({ api: "Checking…", database: "Checking…" });
    async function check() {
      try {
        const api = await checkEndpoint("/api/v1/health", controller.signal);
        const ready = await checkEndpoint("/api/v1/ready", controller.signal);
        setStatus({
          api: api.ok && api.data.status === "ok" ? "Connected" : "Unavailable",
          database: ready.ok && ready.data.status === "ready" ? "Connected" : (ready.data.database === "not_configured" ? "Not configured" : "Unavailable"),
        });
      } catch (error) {
        if (!controller.signal.aborted) setStatus({ api: "Unavailable", database: "Not checked" });
      } finally {
        if (!controller.signal.aborted) setChecking(false);
      }
    }
    check();
    return () => controller.abort();
  }, [attempt]);

  return (
    <>
    <div className="dev-banner" role="note">
      <strong>This system is under development.</strong> Use fictional data only. Never enter real patient information.
    </div>
    <main className="shell">
      <header><span className="eyebrow">THEMBA HOSPITAL · ORTHOPAEDICS</span><span className="badge">DEVELOPMENT</span></header>
      <section className="hero">
        <p className="eyebrow">STAFF PORTAL</p>
        <h1>Ward Operations<br />Dashboard</h1>
        <p>Manage admissions, placements and inpatient notes at the fictional demonstration hospital.</p>
      </section>
      <div className="columns">
      <StaffAccess />
      <section className="panel" aria-label="System connection status" aria-live="polite">
        <h2>System status</h2>
        <div className="row"><span>React frontend</span><strong className="good">Running</strong></div>
        <div className="row"><span>FastAPI backend</span><strong className={status.api === "Connected" ? "good" : ""}>{status.api}</strong></div>
        <div className="row"><span>PostgreSQL</span><strong className={status.database === "Connected" ? "good" : ""}>{status.database}</strong></div>
        <button onClick={() => setAttempt(value => value + 1)} disabled={checking}>{checking ? "Checking…" : "Check connection"}</button>
      </section>
      </div>
      <footer>Demonstration only · Never enter real patient information.</footer>
    </main>
    </>
  );
}
