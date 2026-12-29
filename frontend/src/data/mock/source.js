import { reset, table } from "./store.js";

// Who is using the demo. Step 1.3 adds the "View as" switch.
const viewer = { staffId: "staff-alpha", hospitalId: "hosp-a", departmentId: "dep-a" };

const mine = (row) => row.hospitalId === viewer.hospitalId && row.departmentId === viewer.departmentId;
const list = (name) => async () => table(name).filter(mine);

export const mockSource = {
  session: {
    current: async () => {
      const membership = table("memberships").find((m) => m.staffId === viewer.staffId && mine(m) && m.status === "approved");
      if (!membership) throw new Error("No approved access to this hospital.");
      return {
        staff: table("staff").find((s) => s.id === viewer.staffId),
        hospital: table("hospitals").find((h) => h.id === viewer.hospitalId),
        department: table("departments").find((d) => d.id === viewer.departmentId),
        membership,
      };
    },
  },
  setup: { wards: list("wards"), cubicles: list("cubicles"), transferHospitals: list("transferHospitals"), memberships: list("memberships") },
  patients: { patients: list("patients"), admissions: list("admissions"), stays: list("stays"), activity: list("activity"), notes: list("notes"), tasks: list("tasks") },
  theatre: { operations: list("operations"), images: list("images") },
  calls: { calls: list("calls"), entries: list("callEntries") },
  clinic: { clinics: list("clinics"), bookings: list("clinicBookings"), days: list("clinicDays") },
  outreach: { visits: list("outreachVisits"), patients: list("outreachPatients") },
  stock: { locations: list("stockLocations"), items: list("stockItems"), movements: list("stockMovements"), counts: list("stockCounts") },
  reports: { comments: list("reportComments") },
  demo: { reset: async () => reset() },
};
