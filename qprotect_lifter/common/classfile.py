from __future__ import annotations
import struct
from dataclasses import dataclass, field
from typing import Iterator

CP_UTF8 = 1
CP_INTEGER = 3
CP_FLOAT = 4
CP_LONG = 5
CP_DOUBLE = 6
CP_CLASS = 7
CP_STRING = 8
CP_FIELDREF = 9
CP_METHODREF = 10
CP_INTERFACE_METHODREF = 11
CP_NAME_AND_TYPE = 12
CP_METHOD_HANDLE = 15
CP_METHOD_TYPE = 16
CP_DYNAMIC = 17
CP_INVOKE_DYNAMIC = 18
CP_MODULE = 19
CP_PACKAGE = 20


class ClassfileError(Exception):
    pass


@dataclass
class CpEntry:
    tag: int
    raw: tuple


@dataclass
class Attribute:
    name: str
    data: bytes


@dataclass
class Method:
    access: int
    name: str
    descriptor: str
    attributes: list[Attribute]

    def code_attribute(self) -> Attribute | None:
        for a in self.attributes:
            if a.name == "Code":
                return a
        return None

    def code(self) -> bytes:
        attr = self.code_attribute()
        if attr is None:
            return b""
        _max_stack, _max_locals = struct.unpack_from(">HH", attr.data, 0)
        code_length = struct.unpack_from(">I", attr.data, 4)[0]
        return attr.data[8 : 8 + code_length]


@dataclass
class Field:
    access: int
    name: str
    descriptor: str
    attributes: list[Attribute]


@dataclass
class Classfile:
    minor: int
    major: int
    constant_pool: list[CpEntry | None]
    access: int
    this_class: str
    super_class: str | None
    interfaces: list[str]
    fields: list[Field]
    methods: list[Method]
    attributes: list[Attribute] = field(default_factory=list)

    def cp_utf8(self, index: int) -> str:
        entry = self.constant_pool[index]
        if entry is None or entry.tag != CP_UTF8:
            raise ClassfileError(f"cp[{index}] is not a Utf8")
        return entry.raw[0]

    def cp_class_name(self, index: int) -> str:
        entry = self.constant_pool[index]
        if entry is None or entry.tag != CP_CLASS:
            raise ClassfileError(f"cp[{index}] is not a Class")
        return self.cp_utf8(entry.raw[0])

    def cp_string(self, index: int) -> str:
        entry = self.constant_pool[index]
        if entry is None or entry.tag != CP_STRING:
            raise ClassfileError(f"cp[{index}] is not a String")
        return self.cp_utf8(entry.raw[0])

    def cp_ref(self, index: int) -> tuple[str, str, str]:
        entry = self.constant_pool[index]
        if entry is None or entry.tag not in (
            CP_FIELDREF,
            CP_METHODREF,
            CP_INTERFACE_METHODREF,
        ):
            raise ClassfileError(f"cp[{index}] is not a member ref")
        class_idx, nat_idx = entry.raw
        owner = self.cp_class_name(class_idx)
        nat = self.constant_pool[nat_idx]
        name = self.cp_utf8(nat.raw[0])
        desc = self.cp_utf8(nat.raw[1])
        return (owner, name, desc)


class _Reader:
    __slots__ = ("buf", "pos")

    def __init__(self, buf: bytes) -> None:
        self.buf = buf
        self.pos = 0

    def u1(self) -> int:
        v = self.buf[self.pos]
        self.pos += 1
        return v

    def u2(self) -> int:
        v = struct.unpack_from(">H", self.buf, self.pos)[0]
        self.pos += 2
        return v

    def u4(self) -> int:
        v = struct.unpack_from(">I", self.buf, self.pos)[0]
        self.pos += 4
        return v

    def take(self, n: int) -> bytes:
        v = self.buf[self.pos : self.pos + n]
        self.pos += n
        return v


def parse(data: bytes) -> Classfile:
    r = _Reader(data)
    magic = r.u4()
    if magic != 3405691582:
        raise ClassfileError("bad magic")
    minor = r.u2()
    major = r.u2()
    cp_count = r.u2()
    cp: list[CpEntry | None] = [None] * cp_count
    i = 1
    while i < cp_count:
        tag = r.u1()
        if tag == CP_UTF8:
            length = r.u2()
            raw = r.take(length).decode("utf-8", errors="replace")
            cp[i] = CpEntry(tag, (raw,))
        elif tag in (CP_INTEGER, CP_FLOAT):
            cp[i] = CpEntry(tag, (r.u4(),))
        elif tag in (CP_LONG, CP_DOUBLE):
            hi = r.u4()
            lo = r.u4()
            cp[i] = CpEntry(tag, (hi, lo))
            i += 1
        elif tag in (CP_CLASS, CP_STRING, CP_METHOD_TYPE, CP_MODULE, CP_PACKAGE):
            cp[i] = CpEntry(tag, (r.u2(),))
        elif tag in (
            CP_FIELDREF,
            CP_METHODREF,
            CP_INTERFACE_METHODREF,
            CP_NAME_AND_TYPE,
            CP_DYNAMIC,
            CP_INVOKE_DYNAMIC,
        ):
            cp[i] = CpEntry(tag, (r.u2(), r.u2()))
        elif tag == CP_METHOD_HANDLE:
            cp[i] = CpEntry(tag, (r.u1(), r.u2()))
        else:
            raise ClassfileError(f"unknown cp tag {tag} at index {i}")
        i += 1
    access = r.u2()
    this_class_idx = r.u2()
    super_class_idx = r.u2()
    interfaces_count = r.u2()
    interface_idxs = [r.u2() for _ in range(interfaces_count)]

    def read_attrs(count: int) -> list[Attribute]:
        out = []
        for _ in range(count):
            name_idx = r.u2()
            length = r.u4()
            data = r.take(length)
            name = cp[name_idx].raw[0] if cp[name_idx] else ""
            out.append(Attribute(name, data))
        return out

    fields_count = r.u2()
    fields = []
    for _ in range(fields_count):
        f_access = r.u2()
        f_name = cp[r.u2()].raw[0]
        f_desc = cp[r.u2()].raw[0]
        f_attrs = read_attrs(r.u2())
        fields.append(Field(f_access, f_name, f_desc, f_attrs))
    methods_count = r.u2()
    methods = []
    for _ in range(methods_count):
        m_access = r.u2()
        m_name = cp[r.u2()].raw[0]
        m_desc = cp[r.u2()].raw[0]
        m_attrs = read_attrs(r.u2())
        methods.append(Method(m_access, m_name, m_desc, m_attrs))
    class_attrs = read_attrs(r.u2())
    cf = Classfile(
        minor=minor,
        major=major,
        constant_pool=cp,
        access=access,
        this_class=cp[cp[this_class_idx].raw[0]].raw[0],
        super_class=cp[cp[super_class_idx].raw[0]].raw[0] if super_class_idx else None,
        interfaces=[cp[cp[i].raw[0]].raw[0] for i in interface_idxs],
        fields=fields,
        methods=methods,
        attributes=class_attrs,
    )
    return cf


def iter_strings(cf: Classfile) -> Iterator[str]:
    for entry in cf.constant_pool:
        if entry is not None and entry.tag == CP_UTF8:
            yield entry.raw[0]
