import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";
import { exportProject, stageImport } from "../application/project-service";
import { buildPortableZip, stagePortableZipImport } from "../application/portable-zip";

const root = resolve(process.cwd(), "../..", "00_CONTROL_MAESTRO/Manifiestos");
const fixtures = [
  "2026-10-09_Paquete_Proyecto_Framework_Boticario_Digital_101_v1_0",
  "2026-10-10_Paquete_Proyecto_Framework_Boticario_Digital_101_v1_1",
];

describe("Boticario historical portable packages", () => {
  for (const fixture of fixtures) {
    it("validates and roundtrips " + fixture, () => {
      const json = stageImport(JSON.parse(readFileSync(resolve(root, fixture + ".json"), "utf8")));
      const zip = stagePortableZipImport(readFileSync(resolve(root, fixture + ".zip")));
      expect(zip.project).toEqual(json.project);
      expect(stageImport(exportProject(zip.project)).project).toEqual(json.project);
      expect(stagePortableZipImport(buildPortableZip(zip.project)).project).toEqual(json.project);
    });
  }
});
