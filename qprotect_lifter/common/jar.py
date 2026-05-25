from __future__ import annotations
import zipfile
from pathlib import Path
from typing import Iterator


def iter_class_entries(jar_path: Path) -> Iterator[tuple[str, bytes]]:
    with zipfile.ZipFile(jar_path) as z:
        for name in z.namelist():
            if name.endswith(".class"):
                yield (name, z.read(name))


def iter_vm_entries(jar_path: Path) -> Iterator[tuple[str, bytes]]:
    with zipfile.ZipFile(jar_path) as z:
        for name in z.namelist():
            if name.endswith(".vm"):
                yield (name, z.read(name))


def read_entry(jar_path: Path, name: str) -> bytes:
    with zipfile.ZipFile(jar_path) as z:
        return z.read(name)


def list_entries(jar_path: Path) -> list[str]:
    with zipfile.ZipFile(jar_path) as z:
        return z.namelist()
