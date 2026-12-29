import path from "node:path";
import { build } from "vite";
import { beforeEach, expect, test, vi } from "vitest";
import { breaksDoorway, oneDoorway } from "../../build-checks/one-doorway.js";
import { dateSA, fullDaysBetween } from "../rules/time.js";
import { standardData } from "./mock/seed.js";

const NOW = "2026-12-28T22:30:00Z"; // 00:30 on 29 December in South Africa
const data = standardData(NOW);
const rows = Object.entries(data).flatMap(([name, list]) => list.map((row) => ({ name, row })));

function browser() {
  const kept = new Map();
  return { getItem: (k) => kept.get(k) ?? null, setItem: (k, v) => kept.set(k, v) };
}
beforeEach(() => { vi.resetModules(); vi.stubGlobal("localStorage", browser()); });

test("every record has a hospital and a department", () => {
  const shared = ["hospitals", "departments", "staff"];
  const homeless = rows.filter(({ name, row }) => !shared.includes(name) && !(row.hospitalId && row.departmentId));
  expect(homeless).toEqual([]);
});

test("every id is unique and every link points to a record of the same hospital", () => {
  const byId = new Map(rows.map(({ row }) => [row.id, row]));
  expect(byId.size).toBe(rows.length);
  const links = ["hospitalId", "departmentId", "patientId", "admissionId", "wardId", "cubicleId", "outreachPatientId", "operationId", "callId", "clinicId", "visitId", "siteId", "itemId", "locationId", "hospitalFromId", "staffId", "admittedBy", "leadSurgeonId", "addedBy", "receivingDoctorId", "enteredBy"];
  for (const { row } of rows) for (const link of links) {
    if (row[link] == null) continue;
    const target = byId.get(row[link]);
    expect(target, `${row.id} ${link}`).toBeDefined();
    if (row.hospitalId && target.hospitalId) expect(target.hospitalId, `${row.id} ${link}`).toBe(row.hospitalId);
  }
});

test("patients have initials only: no names, birth dates, ID or real contact numbers", () => {
  const people = [...data.patients, ...data.callEntries, ...data.clinicBookings, ...data.outreachPatients];
  for (const p of people) {
    expect(p.initials).toMatch(/^([A-Z]\.){2,3}$/);
    expect(Object.keys(p).join()).not.toMatch(/name|surname|birth|idNumber|address|nextOfKin/i);
    if (p.contactNumber) expect(p.contactNumber).toMatch(/^000 /);
    if (p.fileNo) expect(p.fileNo).toMatch(/^26\/9\d{4}$/);
  }
});

test("dates follow South African time and no placeholder is left", () => {
  expect(JSON.stringify(data)).not.toContain("{today");
  expect(data.operations.find((o) => o.admissionId === "adm-dd").date).toBe("2026-12-30");
  expect(data.clinicBookings.find((b) => b.initials === "G.G.").date).toBe("2026-12-29");
  expect(data.admissions.find((a) => a.id === "adm-aa").admittedAt).toBe("2026-12-25T14:20:00+02:00");
});

test("September 2026 holds the hand-worked numbers", () => {
  const inSeptember = (d) => d?.startsWith("2026-09");
  const stays = data.admissions.filter((a) => inSeptember(a.admittedAt)).map((a) => fullDaysBetween(a.admittedAt, a.closedAt));
  expect(stays.sort((a, b) => a - b)).toEqual([0, 2, 5, 10]);
  const operations = data.operations.filter((o) => inSeptember(o.listedAt));
  const count = (s) => operations.filter((o) => o.status === s).length;
  expect([operations.length, count("done"), count("cancelled"), count("awaiting")]).toEqual([10, 6, 3, 1]);
  expect(operations.filter((o) => o.status === "cancelled").every((o) => o.cancelReason)).toBe(true);
  expect(operations.filter((o) => o.start).map((o) => o.start.slice(8, 16)).sort()).toEqual(["08T15:59", "09T07:59", "15T16:00", "16T08:00", "19T11:00", "24T10:00"]);
  const bookings = data.clinicBookings.filter((b) => inSeptember(b.date));
  expect([bookings.length, bookings.filter((b) => b.cancelledOn < b.date && b.cancelledOn).length, bookings.filter((b) => b.cancelledOn === b.date).length, bookings.filter((b) => b.status === "noshow").length]).toEqual([22, 2, 1, 3]);
  expect(data.operations.filter((o) => o.status === "cancelled" && !o.cancelReason).map((o) => o.cancelledAt.slice(0, 7))).toEqual(["2026-10"]);
});

test("cancelled counts on cards match the operations", () => {
  for (const a of data.admissions) expect(a.cancellations, a.id).toBe(data.operations.filter((o) => o.admissionId === a.id && o.status === "cancelled").length);
});

test("screens see their own hospital only, and get copies", async () => {
  const layer = await import("./index.js");
  const people = await layer.patients.patients();
  expect(people.map((p) => p.initials)).not.toContain("H.H.");
  expect((await layer.setup.wards()).length).toBe(18);
  people[0].initials = "Z.Z.";
  expect((await layer.patients.patients())[0].initials).toBe("A.A.");
  expect((await layer.session.current()).staff.name).toBe("Dr Alpha");
});

test("a change is kept, a failed one is not, and reset gives exactly the standard data", async () => {
  const store = await import("./mock/store.js");
  const layer = await import("./index.js");
  store.change((t) => { t.patients[0].initials = "Z.Z."; });
  expect(store.table("patients")[0].initials).toBe("Z.Z.");
  expect(() => store.change((t) => { t.patients = []; throw new Error("stop"); })).toThrow("stop");
  expect(store.table("patients")[0].initials).toBe("Z.Z.");
  await layer.demo.reset();
  const today = standardData();
  for (const name of Object.keys(today)) expect(store.table(name)).toEqual(today[name]);
});

test("a full or blocked browser store is reported, not hidden", async () => {
  vi.stubGlobal("localStorage", { getItem: () => { throw new Error("blocked"); }, setItem: () => { throw new Error("full"); } });
  const store = await import("./mock/store.js");
  expect(store.table("patients")[0].initials).toBe("A.A.");
  expect(() => store.change((t) => { t.patients[0].initials = "Z.Z."; })).toThrow(/could not save/);
  expect(store.table("patients")[0].initials).toBe("A.A.");
});

test("damaged or older saved data is replaced by the standard data", async () => {
  for (const bad of ["{broken", '{"version":0,"tables":{"patients":[]}}', "null"]) {
    vi.resetModules();
    localStorage.setItem("wards-demo", bad);
    expect((await import("./mock/store.js")).table("patients").length).toBe(data.patients.length);
  }
});

test("the build fails when a screen reads the fake files directly", async () => {
  const folder = path.resolve("src/data");
  expect(breaksDoorway("C:/x/src/screens/A.jsx", "C:/x/src/data/index.js", "C:/x/src/data")).toBe(false);
  expect(breaksDoorway("C:\\x\\src\\screens\\A.jsx", "C:\\x\\src\\data\\mock\\store.js", "C:\\x\\src\\data")).toBe(true);
  const attempt = (file) => build({ configFile: false, logLevel: "silent", plugins: [oneDoorway(folder)], build: { write: false, minify: false, rollupOptions: { input: path.resolve("tests/fixtures", file) } } });
  await expect(attempt("screen-reading-fake-files.js")).rejects.toThrow(/Import from src\/data\/index\.js/);
  await expect(attempt("screen-using-doorway.js")).resolves.toBeDefined();
});

test("today is worked out from the clock when no time is given", () => {
  expect(standardData().clinicBookings.find((b) => b.initials === "G.G.").date).toBe(dateSA());
});
