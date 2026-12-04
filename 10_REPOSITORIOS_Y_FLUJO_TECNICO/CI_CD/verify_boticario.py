"""Read-only structural and historical checks, not clinical validation."""
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile

BASE = "86fcfaffb4dbfbd4177a5c9f5cf8f039c4e693a7"
ROOT = Path(__file__).resolve().parents[2]
MANIFEST = "00_CONTROL_MAESTRO/Manifiestos/2026-10-10_Manifest_Cierre_Sesion_Boticario_v1_0.json"

def check(condition, message):
    if not condition:
        raise AssertionError(message)
    print("PASS:", message)

def read_json(path):
    return json.loads((ROOT / path).read_bytes())

def blob(ref, path):
    return subprocess.check_output(["git", "show", f"{ref}:{path}"], cwd=ROOT)

def mvp():
    a = read_json("plantas.json")
    b = read_json("boticario_101_plantas_completo.json")
    check(len(a) == len(b) == 101, "101 records per catalog")
    check(len({x["id"] for x in a}) == len({x["id"] for x in b}) == 101, "unique IDs")
    by_id = {x["id"]: x for x in b}
    check({x["id"] for x in a} == set(by_id), "matching ID sets")
    check(all(x["sci"] == by_id[x["id"]]["taxonomia"]["nombre_cientifico"] and x["fam"] == by_id[x["id"]]["taxonomia"]["familia"] for x in a), "matching taxonomy")
    fields = set(a[0])
    check(len(fields) == 25 and all(set(x) == fields for x in a), "uniform 25-field baseline")
    check(all(x["risk"] in {"bajo", "moderado", "alto"} and x["n"].strip() and x["sci"].strip() for x in a), "risk categories and names")
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    scripts = re.findall(r"<script\b[^>]*>(.*?)</script\s*>", html, re.I | re.S)
    check(len(scripts) == 1, "one inline script baseline")
    with tempfile.TemporaryDirectory() as tmp:
        file = Path(tmp) / "mvp.js"
        file.write_text(scripts[0], encoding="utf-8")
        subprocess.run(["node", "--check", str(file)], check=True)
    print("PASS: JS syntax")
    print("OBSERVATION: empty refs", sum(not x["refs"] for x in a))
    print("OBSERVATION: high risk with empty refs", sum(x["risk"] == "alto" and not x["refs"] for x in a))
    print("OBSERVATION: innerHTML occurrences", html.count("innerHTML"))
    print("LIMIT: no browser, XSS exploitation, accessibility or clinical validation")

def continuity():
    states = [
        ("Octubre A", BASE, MANIFEST, 26),
        ("Octubre B", "3dd1cb12b0ff6d63676c7a6909dc9190a2a63da8",
         MANIFEST, 26),
        ("Diciembre",
         "d30d737fb466a3d9750e7c91dbf26000d155de96",
         "00_CONTROL_MAESTRO/Manifiestos/"
         "2026-12-02_Manifest_Cierre_Reactivacion_Boticario_v0_1.json",
         18),
    ]

    total = 0

    for label, ref, manifest, count in states:
        print("\nESTADO:", label, ref)
        products = json.loads(blob(ref, manifest))["productos"]
        check(len(products) == count, "manifest count")
        check(len({x["ruta"] for x in products}) == count,
              "unique manifest paths")

        for item in products:
            path = item["ruta"]
            raw = blob(ref, path)
            check(
                len(raw) == item["bytes"]
                and hashlib.sha256(raw).hexdigest() == item["sha256"],
                path
            )

            if path.endswith(".zip"):
                with zipfile.ZipFile(io.BytesIO(raw)) as z:
                    check(z.testzip() is None, "ZIP CRC: " + path)

            total += 1

    check(
        (ROOT / MANIFEST).read_bytes()
        == blob(states[1][1], MANIFEST),
        "current October manifest matches recovered closure"
    )
    print("TOTAL VERIFIED:", total)
    print("LIMIT: integrity is not proof of authorship")


if __name__ == "__main__":
    {"mvp": mvp, "continuity": continuity}[sys.argv[1]]()
