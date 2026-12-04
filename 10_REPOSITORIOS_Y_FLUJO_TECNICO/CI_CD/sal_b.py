#!/usr/bin/env python3
"""SAL-B v1.0. Git fast-forward + additive custody. Standard library only."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import unicodedata
import uuid
import zipfile
from datetime import datetime, timezone

VERSION = "1.0"
BRANCH = "prototipo/framework-v5.1.0"
REMOTE = "https://github.com/ricardojuanmorales/boticario-digital.git"
MAX_FILE = 128 * 1024**2
MAX_TOTAL = 512 * 1024**2
MAX_ENTRIES = 4096

def require(condition, message):
    if not condition:
        raise ValueError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def stamp():
    return datetime.now(timezone.utc).isoformat()

def canonical(s):
    return unicodedata.normalize("NFKC", s).casefold()

def safe(root, rel):
    require(isinstance(rel, str) and "\\" not in rel and
            all(x not in ("", ".", "..") for x in rel.split("/")) and
            not any(ord(c) < 32 for c in rel), "Ruta insegura: " + str(rel))
    cur = root
    for part in rel.split("/"):
        require(cur.is_dir() and not cur.is_symlink() or not cur.exists() and not cur.is_symlink(),
                "Ancestro no válido: " + str(cur))
        if cur.is_dir():
            matches = [x.name for x in cur.iterdir() if canonical(x.name) == canonical(part)]
            require(not matches or matches == [part], "Colisión de nombre: " + str(cur / part))
        cur = cur / part
        require(not cur.is_symlink(), "Enlace no permitido: " + str(cur))
    return cur

def target(root, rel):
    require(isinstance(rel, str), "Ruta no textual")
    parts = rel.split("/")
    require((len(parts) >= 5 and parts[:2] == ["biblioteca", "especies"]) or
            (len(parts) >= 4 and parts[:2] in (["mediateca", "indices"], ["mediateca", "derivados"])),
            "Destino fuera de custodia: " + rel)
    return safe(root, rel)

def git(repo, *args):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True, env=env).strip()

def repo_state(root):
    repo = safe(root, "repositorio")
    require(repo.is_dir() and safe(repo, ".git").is_dir(), "Clon Git ordinario requerido")
    require(Path(git(repo, "rev-parse", "--show-toplevel")).resolve() == repo.resolve(), "Raíz Git incorrecta")
    require(git(repo, "remote", "get-url", "--all", "origin") == REMOTE, "Origin inesperado")
    require(git(repo, "branch", "--show-current") == BRANCH, "Rama incorrecta; no se cambia automáticamente")
    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply", "sequencer", "BISECT_START"):
        require(not (repo / ".git" / marker).exists(), "Operación Git pendiente: " + marker)
    require(not git(repo, "status", "--porcelain", "--untracked-files=all"), "Repositorio sucio")
    return repo, git(repo, "rev-parse", "HEAD")

def sync_git(root, dry):
    repo, before = repo_state(root)
    if not dry:
        git(repo, "fetch", "--no-tags", "origin", "refs/heads/" + BRANCH + ":refs/remotes/origin/" + BRANCH)
        require(repo_state(root)[1] == before, "HEAD cambió durante fetch")
    remote = git(repo, "rev-parse", "refs/remotes/origin/" + BRANCH)
    status = subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", before, remote]).returncode
    require(status == 0, "Hay commits locales exclusivos o divergencia; no se fusiona")
    print("GIT:", before, "->", remote, "(referencia cacheada)" if dry else "")
    if not dry and remote != before:
        git(repo, "merge", "--ff-only", "--no-overwrite-ignore", remote)
    after = repo_state(root)[1]
    require(after == (before if dry else remote), "HEAD inesperado")
    return {"antes": before, "objetivo": remote, "despues": after}

def read_json(path):
    require(path.is_file() and not path.is_symlink(), "JSON ausente o no regular: " + str(path))
    return json.loads(path.read_text(encoding="utf-8"))

def existing_ok(dest, data):
    if dest.exists():
        require(dest.is_file() and not dest.is_symlink(), "Destino no regular: " + str(dest))
        require(dest.stat().st_size == len(data) and sha(dest.read_bytes()) == sha(data),
                "Conflicto: no se sobrescribe " + str(dest))
        return True
    return False

def load_package(root, path, expected):
    require(re.fullmatch(r"[0-9a-fA-F]{64}", expected or ""), "SHA-256 externo obligatorio")
    require(path.is_file() and path.stat().st_size <= MAX_TOTAL, "ZIP ausente o demasiado grande")
    raw = path.read_bytes()
    digest = sha(raw)
    require(digest == expected.lower(), "SHA-256 del ZIP incorrecto")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        infos = z.infolist()
        require(len(infos) <= MAX_ENTRIES and sum(x.file_size for x in infos) <= MAX_TOTAL,
                "ZIP excede límites")
        names = [x.filename for x in infos]
        require(len({canonical(n) for n in names}) == len(names), "Entradas ZIP duplicadas")
        for x in infos:
            require(x.file_size <= MAX_FILE and not x.is_dir() and
                    stat.S_IFMT(x.external_attr >> 16) in (0, stat.S_IFREG),
                    "Entrada ZIP no regular o demasiado grande")
        m = json.loads(z.read("actualizacion.json"))
        pid = m["id"]
        require(isinstance(pid, str) and re.fullmatch(r"BD101-[0-9]{4}", pid)
                and int(pid[-4:]) > 0, "ID inválido")
        require(m["version_protocolo"] in ("0.1", "1.0") and
                m["tipo"] == "incremental-aditivo", "Protocolo no admitido")
        items = m["archivos"]
        require(isinstance(items, list) and 0 < len(items) <= MAX_ENTRIES, "Lista inválida")
        planned = []
        seen = set()
        for item in items:
            rel = item["ruta"]
            dest = target(root, rel)
            key = canonical(rel)
            require(key not in seen, "Ruta duplicada")
            seen.add(key)
            data = z.read("payload/" + rel)
            require(type(item["bytes"]) is int and len(data) == item["bytes"] and
                    sha(data) == item["sha256"], "Integridad de recurso: " + rel)
            existing_ok(dest, data)
            planned.append((rel, data))
        require(not any(a != b and b.startswith(a + "/") for a in seen for b in seen),
                "Colisión archivo/directorio")
        allowed = {"actualizacion.json"} | {"payload/" + rel for rel, _ in planned}
        if m["version_protocolo"] == "0.1":
            allowed.add("__main__.py")  # compatibility: never execute
        require(set(names) <= allowed, "Entradas no declaradas")
    receipt = safe(root, ".sincronizacion/recibos/sal-b-" + pid + ".json")
    if receipt.exists():
        old = read_json(receipt)
        require(old.get("paquete") == pid and old.get("sha256_zip") == digest and
                old.get("estado") == "aplicado", "ID reutilizado con otro ZIP o recibo inválido")
    for n in range(1, int(pid[-4:])):
        prev = "BD101-%04d" % n
        new = safe(root, ".sincronizacion/recibos/sal-b-" + prev + ".json")
        legacy = safe(root, ".sincronizacion/recibos/" + prev + ".json")
        old = read_json(new if new.exists() else legacy)
        require(old.get("paquete") == prev and old.get("estado") == "aplicado",
                "Falta actualización anterior: " + prev)
    return pid, digest, planned, receipt

def publish_new(dest, data):
    if existing_ok(dest, data):
        return False
    dest.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".sal-b-", dir=dest.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.link(tmp, dest)  # atomic, fails if destination already exists
        require(existing_ok(dest, data), "Error de verificación posterior")
    finally:
        os.unlink(tmp)
    return True

def write_receipt(path, obj):
    publish_new(path, (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode())

def run(args):
    root = Path(args.root).expanduser().absolute()
    require(root.is_dir() and not root.is_symlink() and not (root / ".git").exists()
            and not (root / ".git").is_symlink(), "Raíz migrada requerida")
    require(bool(args.paquete) == bool(args.sha256), "Indicar paquete y SHA-256 juntos")
    require(not args.solo_custodia or args.paquete, "Modo custodia requiere ZIP")
    lock = safe(root, ".sincronizacion/sal-b.lock")
    require(not lock.exists(), "Bloqueo SAL-B presente; comprobar proceso antes de retirar")
    owned = False
    try:
        if not args.dry_run:
            lock.parent.mkdir(parents=True, exist_ok=True)
            lock.mkdir()
            owned = True
        package = load_package(root, Path(args.paquete).expanduser(), args.sha256) if args.paquete else None
        if package:
            for rel, data in package[2]:
                print("YA EXISTE" if existing_ok(target(root, rel), data) else "NUEVO", rel)
        git_result = None if args.solo_custodia else sync_git(root, args.dry_run)
        if args.dry_run:
            print("SIMULACIÓN: sin instalación ni fetch")
            return
        count = 0
        if package:
            pid, digest, planned, receipt = package
            for rel, data in planned:
                count += publish_new(target(root, rel), data)
            for rel, data in planned:
                require(existing_ok(target(root, rel), data), "Recurso ausente")
            if not receipt.exists():
                write_receipt(receipt, {"paquete": pid, "sha256_zip": digest, "estado": "aplicado",
                    "fecha_utc": stamp(), "archivos_verificados": len(planned), "version_sal_b": VERSION})
            print("CUSTODIA:", len(planned), "verificados;", count, "nuevos")
        run_receipt = safe(root, ".sincronizacion/recibos/ejecucion-" + uuid.uuid4().hex + ".json")
        write_receipt(run_receipt, {"estado": "completado", "fecha_utc": stamp(),
            "version_sal_b": VERSION, "git": git_result, "paquete": package[0] if package else None,
            "nuevos": count})
        print("OK: recibo", run_receipt.name)
    finally:
        if owned:
            lock.rmdir()

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("accion", choices=["sincronizar"])
    ap.add_argument("--root", default=str(Path.home() / "boticario-digital"))
    ap.add_argument("--paquete")
    ap.add_argument("--sha256")
    ap.add_argument("--solo-custodia", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    try:
        run(args)
    except (Exception, KeyboardInterrupt) as e:
        print("DETENIDO:", e, file=sys.stderr)
        print("Puede haber avance Git o archivos nuevos ya verificados. No borrar ni forzar; revisar y repetir.", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
