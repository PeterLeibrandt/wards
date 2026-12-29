// Order shown on the registration form.
export const REGISTRATION_ROLES = [
  ["medical_intern", "Medical Intern"],
  ["medical_officer", "Medical Officer"],
  ["registrar", "Registrar Doctor"],
  ["consultant", "Consultant"],
  ["nurse", "Nurse"],
];

// "doctor" covers accounts created before grades were added.
const LABELS = { doctor: "Doctor", ...Object.fromEntries(REGISTRATION_ROLES) };

export function roleLabel(role) {
  return LABELS[role] ?? role;
}

export function isDoctor(role) {
  return role !== "nurse" && role in LABELS;
}
