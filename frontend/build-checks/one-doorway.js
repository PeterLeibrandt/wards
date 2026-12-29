import path from "node:path";

const clean = (file) => file.split("?")[0].replaceAll("\\", "/");

// Only src/data itself may open the files behind its doorway, src/data/index.js.
export function breaksDoorway(importer, target, dataFolder) {
  const [from, to, folder] = [clean(importer), clean(target), clean(dataFolder) + "/"];
  return to.startsWith(folder) && !from.startsWith(folder) && to !== `${folder}index.js`;
}

export function oneDoorway(dataFolder = path.resolve(import.meta.dirname, "../src/data")) {
  return {
    name: "one-doorway",
    enforce: "pre",
    apply: "build",
    async resolveId(source, importer, options) {
      if (!importer) return null;
      const found = await this.resolve(source, importer, { ...options, skipSelf: true });
      if (found && breaksDoorway(importer, found.id, dataFolder)) this.error(`${path.basename(clean(importer))} reads "${source}" directly. Import from src/data/index.js instead.`);
      return found;
    },
  };
}
