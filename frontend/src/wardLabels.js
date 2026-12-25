export function time(value) {
  return new Date(value).toLocaleString("en-ZA", {
    timeZone: "Africa/Johannesburg", dateStyle: "medium", timeStyle: "short",
  });
}

export function duration(minutes) {
  return Math.floor(minutes / 1440) + "d " + Math.floor(minutes / 60) % 24 + "h " + minutes % 60 + "m";
}

export function source(a, data) {
  return [a.source, a.department, data.sites.find(s => s.id === a.site_id)?.name].filter(Boolean).join(" · ");
}

export function place(stay, data) {
  const cubicle = data.cubicles.find(c => c.id === stay.cubicle_id);
  const ward = data.wards.find(w => w.id === cubicle?.ward_id);
  return cubicle ? ward.name + " · " + cubicle.name : [stay.location, stay.details].filter(Boolean).join(" · ");
}

export function diagnosis(i) {
  return [i.category, i.bone, i.position, i.region, i.side, i.fracture_type,
    i.gustilo && "Gustilo " + i.gustilo, i.diagnosis].filter(Boolean).join(" · ");
}
