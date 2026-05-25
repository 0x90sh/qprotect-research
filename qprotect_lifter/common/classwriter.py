from __future__ import annotations
import struct
from . import classfile as cf_mod
from .classfile import (
    CP_CLASS,
    CP_DOUBLE,
    CP_FIELDREF,
    CP_FLOAT,
    CP_INTEGER,
    CP_INTERFACE_METHODREF,
    CP_INVOKE_DYNAMIC,
    CP_LONG,
    CP_METHODREF,
    CP_METHOD_HANDLE,
    CP_METHOD_TYPE,
    CP_NAME_AND_TYPE,
    CP_STRING,
    CP_UTF8,
    Attribute,
    Classfile,
    CpEntry,
    parse,
)


class Cp:

    def __init__(self, existing: list[CpEntry | None] | None = None) -> None:
        if existing is None:
            self.entries: list[CpEntry | None] = [None]
        else:
            self.entries = list(existing)
        self._index: dict[tuple, int] = {}
        for i, e in enumerate(self.entries):
            if e is None:
                continue
            self._index[e.tag, e.raw] = i

    def _add(self, tag: int, raw: tuple, wide: bool = False) -> int:
        key = (tag, raw)
        hit = self._index.get(key)
        if hit is not None:
            return hit
        idx = len(self.entries)
        self.entries.append(CpEntry(tag, raw))
        if wide:
            self.entries.append(None)
        self._index[key] = idx
        return idx

    def add_utf8(self, s: str) -> int:
        return self._add(CP_UTF8, (s,))

    def add_class(self, name: str) -> int:
        n = self.add_utf8(name)
        return self._add(CP_CLASS, (n,))

    def add_string(self, s: str) -> int:
        n = self.add_utf8(s)
        return self._add(CP_STRING, (n,))

    def add_integer(self, v: int) -> int:
        return self._add(CP_INTEGER, (v & 4294967295,))

    def add_float(self, v: float) -> int:
        bits = struct.unpack(">I", struct.pack(">f", v))[0]
        return self._add(CP_FLOAT, (bits,))

    def add_long(self, v: int) -> int:
        hi = v >> 32 & 4294967295
        lo = v & 4294967295
        return self._add(CP_LONG, (hi, lo), wide=True)

    def add_double(self, v: float) -> int:
        bits = struct.unpack(">Q", struct.pack(">d", v))[0]
        hi = bits >> 32 & 4294967295
        lo = bits & 4294967295
        return self._add(CP_DOUBLE, (hi, lo), wide=True)

    def add_name_and_type(self, name: str, desc: str) -> int:
        n = self.add_utf8(name)
        d = self.add_utf8(desc)
        return self._add(CP_NAME_AND_TYPE, (n, d))

    def add_fieldref(self, owner: str, name: str, desc: str) -> int:
        c = self.add_class(owner)
        nat = self.add_name_and_type(name, desc)
        return self._add(CP_FIELDREF, (c, nat))

    def add_methodref(self, owner: str, name: str, desc: str) -> int:
        c = self.add_class(owner)
        nat = self.add_name_and_type(name, desc)
        return self._add(CP_METHODREF, (c, nat))

    def add_interface_methodref(self, owner: str, name: str, desc: str) -> int:
        c = self.add_class(owner)
        nat = self.add_name_and_type(name, desc)
        return self._add(CP_INTERFACE_METHODREF, (c, nat))

    def add_method_type(self, desc: str) -> int:
        d = self.add_utf8(desc)
        return self._add(CP_METHOD_TYPE, (d,))

    def add_method_handle(self, kind: int, ref_index: int) -> int:
        return self._add(CP_METHOD_HANDLE, (kind, ref_index))

    def add_invokedynamic(self, bootstrap_method_attr_index: int, name: str, desc: str) -> int:
        nat = self.add_name_and_type(name, desc)
        return self._add(CP_INVOKE_DYNAMIC, (bootstrap_method_attr_index, nat))

    def serialize(self) -> bytes:
        out = bytearray()
        for entry in self.entries[1:]:
            if entry is None:
                continue
            t = entry.tag
            out.append(t)
            if t == CP_UTF8:
                data = entry.raw[0].encode("utf-8")
                out += struct.pack(">H", len(data))
                out += data
            elif t in (CP_INTEGER, CP_FLOAT):
                out += struct.pack(">I", entry.raw[0])
            elif t in (CP_LONG, CP_DOUBLE):
                out += struct.pack(">II", entry.raw[0], entry.raw[1])
            elif t in (CP_CLASS, CP_STRING, CP_METHOD_TYPE):
                out += struct.pack(">H", entry.raw[0])
            elif t in (
                CP_FIELDREF,
                CP_METHODREF,
                CP_INTERFACE_METHODREF,
                CP_NAME_AND_TYPE,
                CP_INVOKE_DYNAMIC,
            ):
                out += struct.pack(">HH", entry.raw[0], entry.raw[1])
            elif t == CP_METHOD_HANDLE:
                out += struct.pack(">BH", entry.raw[0], entry.raw[1])
            else:
                raise ValueError(f"cannot serialize cp tag {t}")
        return bytes(out)

    def count(self) -> int:
        return len(self.entries)


def build_code(
    max_stack: int,
    max_locals: int,
    code: bytes,
    exception_table: tuple = (),
    line_numbers: tuple = (),
    line_number_table_name_idx: int | None = None,
) -> bytes:
    out = bytearray()
    out += struct.pack(">HHI", max_stack, max_locals, len(code))
    out += code
    out += struct.pack(">H", len(exception_table))
    for sp, ep, hp, ct in exception_table:
        out += struct.pack(">HHHH", sp, ep, hp, ct)
    sub_attrs: list[bytes] = []
    if line_numbers:
        if line_number_table_name_idx is None:
            raise ValueError("line_number_table_name_idx required when emitting line numbers")
        lnt = bytearray()
        lnt += struct.pack(">H", len(line_numbers))
        for sp, ln in line_numbers:
            lnt += struct.pack(">HH", sp, ln)
        sub_attrs.append(struct.pack(">HI", line_number_table_name_idx, len(lnt)) + bytes(lnt))
    out += struct.pack(">H", len(sub_attrs))
    for a in sub_attrs:
        out += a
    return bytes(out)


def _serialize_attribute(cp: Cp, attr: Attribute) -> bytes:
    name_idx = cp.add_utf8(attr.name)
    return struct.pack(">HI", name_idx, len(attr.data)) + attr.data


def _serialize_method_or_field(cp: Cp, access: int, name: str, desc: str, attrs: list[Attribute]) -> bytes:
    out = bytearray()
    out += struct.pack(">HHH", access, cp.add_utf8(name), cp.add_utf8(desc))
    out += struct.pack(">H", len(attrs))
    for a in attrs:
        out += _serialize_attribute(cp, a)
    return bytes(out)


def serialize_classfile(cf: Classfile) -> bytes:
    cp = Cp(cf.constant_pool)
    body = bytearray()
    body += struct.pack(">HH", cf.access, cp.add_class(cf.this_class))
    if cf.super_class is None:
        body += struct.pack(">H", 0)
    else:
        body += struct.pack(">H", cp.add_class(cf.super_class))
    body += struct.pack(">H", len(cf.interfaces))
    for iname in cf.interfaces:
        body += struct.pack(">H", cp.add_class(iname))
    body += struct.pack(">H", len(cf.fields))
    for f in cf.fields:
        body += _serialize_method_or_field(cp, f.access, f.name, f.descriptor, f.attributes)
    body += struct.pack(">H", len(cf.methods))
    for m in cf.methods:
        body += _serialize_method_or_field(cp, m.access, m.name, m.descriptor, m.attributes)
    body += struct.pack(">H", len(cf.attributes))
    for a in cf.attributes:
        body += _serialize_attribute(cp, a)
    out = bytearray()
    out += struct.pack(">IHHH", 3405691582, cf.minor, cf.major, cp.count())
    out += cp.serialize()
    out += body
    return bytes(out)


def rewrite_method(
    cf_bytes: bytes,
    method_name: str,
    method_descriptor: str,
    new_code_attribute_bytes: bytes,
    new_cp_entries: tuple = (),
) -> bytes:
    cf = parse(cf_bytes)
    cp = Cp(cf.constant_pool)
    for fn in new_cp_entries:
        fn(cp)
    cf.constant_pool = cp.entries
    code_name = "Code"
    found = False
    for m in cf.methods:
        if m.name == method_name and m.descriptor == method_descriptor:
            new_attrs = [a for a in m.attributes if a.name != code_name]
            new_attrs.append(Attribute(code_name, new_code_attribute_bytes))
            m.attributes = new_attrs
            found = True
            break
    if not found:
        raise KeyError(f"method {method_name}{method_descriptor} not in class")
    return serialize_classfile(cf)


def remove_method(cf_bytes: bytes, method_name: str, method_descriptor: str) -> bytes:
    cf = parse(cf_bytes)
    cf.methods = [m for m in cf.methods if not (m.name == method_name and m.descriptor == method_descriptor)]
    return serialize_classfile(cf)


def downgrade_major_version(cf_bytes: bytes, target_major: int = 50) -> bytes:
    if len(cf_bytes) < 8:
        raise ValueError("classfile too short")
    out = bytearray(cf_bytes)
    struct.pack_into(">H", out, 6, target_major)
    return bytes(out)


def strip_banner(cf_bytes: bytes, banner_prefix: str = "qProtect 2.0.0") -> bytes:
    cf = parse(cf_bytes)
    for i, e in enumerate(cf.constant_pool):
        if e is not None and e.tag == CP_UTF8 and e.raw[0].startswith(banner_prefix):
            cf.constant_pool[i] = CpEntry(CP_UTF8, ("",))
    return serialize_classfile(cf)


__all__ = [
    "Cp",
    "build_code",
    "rewrite_method",
    "remove_method",
    "serialize_classfile",
    "downgrade_major_version",
    "strip_banner",
]
