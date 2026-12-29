// Paediatric means 12 years and younger. An unknown age is its own group, never adult by default.
const known = (age) => typeof age === "number" && Number.isFinite(age) && age >= 0;
export const isPaediatric = (age) => known(age) && age <= 12;
export function ageGroup(age) {
  if (!known(age)) return "Age unknown";
  return age < 6 ? "Under 6" : age <= 12 ? "6 to 12" : "Adult";
}
