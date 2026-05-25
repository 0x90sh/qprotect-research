from __future__ import annotations

import json
from pathlib import Path

from qprotect_lifter.common.jar import read_entry

MUL = 0x5DEECE66D
INC = 0xB
MASK = (1 << 48) - 1


def xor_with_java_random(data: bytes, seed: int) -> bytes:
    state = (seed ^ MUL) & MASK
    out = bytearray(len(data))
    for i, b in enumerate(data):
        state = (state * MUL + INC) & MASK
        out[i] = b ^ ((state >> 40) & 0xFF)
    return bytes(out)


def load_seed_map(path: Path) -> dict[str, int]:
    data = json.loads(path.read_text(encoding="utf-8"))
    seeds = data.get("seeds", data)
    return {name: int(value, 16) if isinstance(value, str) else int(value) for name, value in seeds.items()}


def decrypt_class(jar: Path, class_name: str, seed: int) -> bytes:
    entry = class_name.replace(".", "/") + ".vm"
    return xor_with_java_random(read_entry(jar, entry), seed)


def decrypt_all(jar: Path, seeds_path: Path, fingerprint_path: Path, out_dir: Path) -> list[Path]:
    seeds = load_seed_map(seeds_path)
    fingerprint = json.loads(fingerprint_path.read_text(encoding="utf-8"))
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for item in fingerprint["classes"]:
        if not item.get("has_vm_payload"):
            continue
        class_name = item["name"].replace("/", ".")
        seed = seeds[class_name]
        payload = decrypt_class(jar, class_name, seed)
        path = out_dir / f"{class_name}.vmraw"
        path.write_bytes(payload)
        written.append(path)
    return written
