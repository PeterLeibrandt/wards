// Every "Other" choice needs text before anything can be saved.
export const isOther = (choice) => /^other\b/i.test((choice || "").trim());
export const otherTextMissing = (choice, text) => isOther(choice) && (text || "").trim() === "";
