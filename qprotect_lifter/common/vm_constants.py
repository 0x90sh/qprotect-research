from __future__ import annotations
import re
from collections import Counter
from dataclasses import dataclass, field
from typing import Iterable, Union
from qprotect_lifter.common.vm_payload import VmConst, VmFile


@dataclass
class VmClassRef:
    cls: str


@dataclass
class VmMethodRef:
    owner: str
    name: str
    desc: str
    is_special: bool = False
    is_interface: bool = False
    is_static: bool = False
    sub_tag: int = -1
    trailing: bool = False


@dataclass
class VmFieldRef:
    owner: str
    name: str
    desc: str
    is_static: bool = False
    sub_tag: int = -1
    trailing: bool = False


@dataclass
class VmStringLdc:
    value: str


@dataclass
class VmTypeLdc:
    cls: str


@dataclass
class VmMethodType:
    desc: str


@dataclass
class VmMethodHandle:
    owner: str
    name: str
    desc: str
    sub_tag: int = -1
    trailing: bool = False


@dataclass
class VmInvokeDynamic:
    name: str
    desc: str
    bootstrap: "VmMethodHandle | VmMethodRef"
    bootstrap_args: list[object] = field(default_factory=list)


@dataclass
class VmPrim:
    kind: str
    value: Union[int, float]


@dataclass
class VmUnknown:
    sub_tag: int
    fields: list[str]
    raw: str


VmConstDecoded = Union[
    VmClassRef,
    VmMethodRef,
    VmFieldRef,
    VmStringLdc,
    VmTypeLdc,
    VmMethodType,
    VmMethodHandle,
    VmInvokeDynamic,
    VmPrim,
    VmUnknown,
]
SUBTAG_TABLE: dict[int, dict] = {
    0: {"kind": "Class", "fields": 1},
    1: {"kind": "FieldRef", "fields": 4, "field_variant": 1},
    2: {"kind": "FieldRef", "fields": 4, "field_variant": 2},
    3: {"kind": "FieldRef", "fields": 4, "field_variant": 3},
    4: {"kind": "FieldRef", "fields": 4, "field_variant": 4},
    5: {"kind": "MethodRef", "fields": 4, "method_variant": 5},
    6: {"kind": "MethodRef", "fields": 4, "method_variant": 6},
    7: {"kind": "MethodRef", "fields": 4, "method_variant": 7},
    9: {"kind": "InterfaceMethodRef", "fields": 4, "method_variant": 9},
    10: {"kind": "MethodRef", "fields": 4, "method_variant": 10, "is_special": True},
    11: {"kind": "InvokeDynamic", "fields": -1},
}
_VALID_SEP_CHARS = re.compile("^[A-Za-z0-9_]+$")
_LEADING_NUM_RE = re.compile("^(\\d+)(.+)$")


def _candidate_substrings(s: str, lo: int = 4, hi: int = 16) -> Iterable[str]:
    n = len(s)
    seen: set[str] = set()
    for L in range(lo, hi + 1):
        if L > n:
            break
        for i in range(0, n - L + 1):
            sub = s[i : i + L]
            if sub in seen:
                continue
            if not _VALID_SEP_CHARS.match(sub):
                continue
            if sub[0].isdigit() or sub[-1].isdigit():
                continue
            seen.add(sub)
            yield sub


def detect_separator(vf: VmFile) -> str | None:
    utfs = [
        c.value
        for m in vf.methods
        for c in m.constants
        if c.tag == 0 and isinstance(c.value, str) and (len(c.value) >= 6)
    ]
    if not utfs:
        return None
    candidates: Counter[str] = Counter()
    for s in utfs:
        mt = _LEADING_NUM_RE.match(s)
        if not mt:
            continue
        try:
            n = int(mt.group(1))
        except ValueError:
            continue
        if n > 50:
            continue
        rest = mt.group(2)
        seen_in_s: Counter[str] = Counter()
        n_rest = len(rest)
        for L in range(4, 17):
            if L > n_rest:
                break
            for i in range(0, n_rest - L + 1):
                sub = rest[i : i + L]
                if not _VALID_SEP_CHARS.match(sub):
                    continue
                if sub[0].isdigit() or sub[-1].isdigit():
                    continue
                seen_in_s[sub] += 1
        for sub, count in seen_in_s.items():
            if count >= 2:
                candidates[sub] += count
    if not candidates:
        head_subs: Counter[str] = Counter()
        for s in utfs:
            mt = _LEADING_NUM_RE.match(s)
            if not mt:
                continue
            try:
                n = int(mt.group(1))
            except ValueError:
                continue
            if n > 50:
                continue
            rest = mt.group(2)
            for L in range(4, 17):
                if L > len(rest):
                    break
                sub = rest[:L]
                if not _VALID_SEP_CHARS.match(sub):
                    continue
                if sub[0].isdigit() or sub[-1].isdigit():
                    continue
                head_subs[sub] += 1
        if not head_subs:
            return None
        best: tuple[int, int, str] | None = None
        for sub, cnt in head_subs.items():
            if cnt < 2:
                continue
            key = (cnt, len(sub), sub)
            if best is None or key > best:
                best = key
        return best[2] if best else None
    scored: list[tuple[int, int, str]] = []
    for sub, cnt in candidates.items():
        scored.append((cnt, len(sub), sub))
    scored.sort(reverse=True)
    return scored[0][2]


def detect_secondary_separator(vf: VmFile, primary: str) -> str | None:
    candidates: Counter[str] = Counter()
    for m in vf.methods:
        for c in m.constants:
            if c.tag != 0 or not isinstance(c.value, str):
                continue
            parts = c.value.split(primary)
            if len(parts) < 2:
                continue
            try:
                st = int(parts[0])
            except ValueError:
                continue
            if st != 11:
                continue
            for field_idx, fld in enumerate(parts[1:], start=1):
                if "H:" in fld or (field_idx == 3 and re.match("^\\d", fld)):
                    pass
                inner = fld
                if inner.startswith(("H:", "M:", "T:")):
                    inner = inner[2:]
                mt = _LEADING_NUM_RE.match(inner)
                if not mt:
                    continue
                rest = mt.group(2)
                for L in range(4, 17):
                    if L > len(rest):
                        break
                    sub = rest[:L]
                    if not _VALID_SEP_CHARS.match(sub):
                        continue
                    if sub[0].isdigit() or sub[-1].isdigit():
                        continue
                    if sub == primary:
                        continue
                    candidates[sub] += 1
    if not candidates:
        return None
    best: tuple[int, int, str] | None = None
    for sub, cnt in candidates.items():
        if cnt < 2:
            continue
        key = (cnt, len(sub), sub)
        if best is None or key > best:
            best = key
    return best[2] if best else None


def _decode_method_or_field(sub_tag: int, parts: list[str]) -> VmConstDecoded:
    entry = SUBTAG_TABLE.get(sub_tag)
    if entry is None:
        return VmUnknown(sub_tag=sub_tag, fields=parts, raw=str(parts))
    if len(parts) != entry.get("fields", -1):
        return VmUnknown(sub_tag=sub_tag, fields=parts, raw=str(parts))
    kind = entry["kind"]
    if kind == "Class":
        return VmClassRef(cls=parts[0])
    if kind == "FieldRef":
        trailing_bool = parts[3].lower() == "true"
        return VmFieldRef(
            owner=parts[0],
            name=parts[1],
            desc=parts[2],
            is_static=trailing_bool,
            sub_tag=sub_tag,
            trailing=trailing_bool,
        )
    if kind == "MethodRef":
        trailing_bool = parts[3].lower() == "true"
        return VmMethodRef(
            owner=parts[0],
            name=parts[1],
            desc=parts[2],
            is_special=bool(entry.get("is_special", False)) or parts[1] == "<init>",
            is_interface=False,
            is_static=False,
            sub_tag=sub_tag,
            trailing=trailing_bool,
        )
    if kind == "InterfaceMethodRef":
        trailing_bool = parts[3].lower() == "true"
        return VmMethodRef(
            owner=parts[0],
            name=parts[1],
            desc=parts[2],
            is_special=False,
            is_interface=True,
            is_static=False,
            sub_tag=sub_tag,
            trailing=trailing_bool,
        )
    return VmUnknown(sub_tag=sub_tag, fields=parts, raw=str(parts))


def _decode_invokedynamic(parts: list[str], secondary: str | None) -> VmConstDecoded:
    if len(parts) < 4:
        return VmUnknown(sub_tag=11, fields=parts, raw=str(parts))
    name = parts[0]
    desc = parts[1]
    boot_blob = parts[2]
    try:
        nargs = int(parts[3])
    except ValueError:
        return VmUnknown(sub_tag=11, fields=parts, raw=str(parts))
    rest_args = parts[4:]
    if nargs >= 0 and len(rest_args) != nargs:
        return VmUnknown(sub_tag=11, fields=parts, raw=str(parts))
    bootstrap: VmMethodHandle | VmMethodRef
    if secondary and secondary in boot_blob:
        bp = boot_blob.split(secondary)
        if len(bp) == 5:
            try:
                st = int(bp[0])
            except ValueError:
                st = -1
            bootstrap = VmMethodHandle(
                owner=bp[1],
                name=bp[2],
                desc=bp[3],
                sub_tag=st,
                trailing=bp[4].lower() == "true",
            )
        else:
            bootstrap = VmMethodHandle(owner="?", name="?", desc=boot_blob)
    else:
        bootstrap = VmMethodHandle(owner="?", name="?", desc=boot_blob)
    boot_args: list[object] = []
    for arg in rest_args:
        if arg.startswith("M:"):
            boot_args.append(VmMethodType(desc=arg[2:]))
        elif arg.startswith("T:"):
            boot_args.append(VmTypeLdc(cls=arg[2:]))
        elif arg.startswith("H:"):
            inner = arg[2:]
            if secondary and secondary in inner:
                bp = inner.split(secondary)
                if len(bp) == 5:
                    try:
                        st = int(bp[0])
                    except ValueError:
                        st = -1
                    boot_args.append(
                        VmMethodHandle(
                            owner=bp[1],
                            name=bp[2],
                            desc=bp[3],
                            sub_tag=st,
                            trailing=bp[4].lower() == "true",
                        )
                    )
                    continue
            boot_args.append(VmMethodHandle(owner="?", name="?", desc=inner))
        else:
            boot_args.append(VmStringLdc(value=arg))
    return VmInvokeDynamic(name=name, desc=desc, bootstrap=bootstrap, bootstrap_args=boot_args)


def decode(
    vmconst: VmConst | str,
    separator: str | None,
    *,
    secondary_separator: str | None = None,
) -> VmConstDecoded:
    if isinstance(vmconst, VmConst):
        tag = vmconst.tag
        value = vmconst.value
    else:
        tag = 0
        value = vmconst
    if tag == 1:
        return VmPrim(kind="long", value=int(value))
    if tag == 2:
        return VmPrim(kind="double", value=float(value))
    if tag == 3:
        return VmPrim(kind="float", value=float(value))
    if tag == 4:
        return VmPrim(kind="double", value=float(value))
    if tag == 5:
        s = str(value)
        if s.startswith("("):
            return VmMethodType(desc=s)
        return VmTypeLdc(cls=s)
    s = str(value)
    if separator is None or separator not in s:
        return VmStringLdc(value=s)
    parts = s.split(separator)
    try:
        sub_tag = int(parts[0])
    except ValueError:
        return VmStringLdc(value=s)
    rest = parts[1:]
    if sub_tag == 11:
        return _decode_invokedynamic(rest, secondary_separator)
    return _decode_method_or_field(sub_tag, rest)


def decode_all(
    vf: VmFile, separator: str | None = None, *, secondary_separator: str | None = None
) -> dict[tuple[int, int], VmConstDecoded]:
    if separator is None:
        separator = detect_separator(vf)
    if secondary_separator is None and separator is not None:
        secondary_separator = detect_secondary_separator(vf, separator)
    out: dict[tuple[int, int], VmConstDecoded] = {}
    for mi, m in enumerate(vf.methods):
        for ci, c in enumerate(m.constants):
            out[mi, ci] = decode(c, separator, secondary_separator=secondary_separator)
    return out
