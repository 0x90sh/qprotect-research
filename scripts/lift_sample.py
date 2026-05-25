from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from qprotect_lifter.common import vm_constants, vm_payload
from qprotect_lifter.common.jar import read_entry
from qprotect_lifter.decrypt import decrypt_all, decrypt_class, load_seed_map
from qprotect_lifter.lifter import lift_class


def lift_one(jar: Path, class_name: str, seed: int, decrypted_dir: Path, out_dir: Path) -> dict:
    decrypted_dir.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)
    vmraw = decrypt_class(jar, class_name, seed)
    vmraw_path = decrypted_dir / f"{class_name}.vmraw"
    vmraw_path.write_bytes(vmraw)
    internal = class_name.replace(".", "/")
    class_bytes = read_entry(jar, internal + ".class")
    parsed = vm_payload.parse(vmraw)
    separator = vm_constants.detect_separator(parsed) or "It8dVA"
    result = lift_class(class_name, class_bytes, vmraw, separator)
    out_path = out_dir / f"{class_name}.class"
    out_path.write_bytes(result.bytes)
    return {
        "class": class_name,
        "output": str(out_path),
        "lifted_methods": len(result.lifted_methods),
        "stubbed_methods": len(result.stub_methods),
        "skipped_methods": len(result.skipped_methods),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jar", type=Path, default=Path("samples/obf-test-1.0-SNAPSHOT-obf.jar"))
    parser.add_argument("--fingerprint", type=Path, default=Path("data/fingerprint.json"))
    parser.add_argument("--seeds", type=Path, default=Path("data/seeds.json"))
    parser.add_argument("--class-name")
    parser.add_argument("--decrypted", type=Path, default=Path("build/decrypted"))
    parser.add_argument("--out", type=Path, default=Path("build/lifted"))
    parser.add_argument("--summary", type=Path, default=Path("build/lift_summary.json"))
    args = parser.parse_args(argv)
    seeds = load_seed_map(args.seeds)
    if args.class_name:
        rows = [lift_one(args.jar, args.class_name, seeds[args.class_name], args.decrypted, args.out)]
    else:
        decrypt_all(args.jar, args.seeds, args.fingerprint, args.decrypted)
        fingerprint = json.loads(args.fingerprint.read_text(encoding="utf-8"))
        rows = []
        for item in fingerprint["classes"]:
            if item.get("has_vm_payload"):
                class_name = item["name"].replace("/", ".")
                rows.append(lift_one(args.jar, class_name, seeds[class_name], args.decrypted, args.out))
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "classes": len(rows),
        "lifted_methods": sum(row["lifted_methods"] for row in rows),
        "stubbed_methods": sum(row["stubbed_methods"] for row in rows),
        "skipped_methods": sum(row["skipped_methods"] for row in rows),
        "results": rows,
    }
    args.summary.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
