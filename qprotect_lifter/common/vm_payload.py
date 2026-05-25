from __future__ import annotations
import struct
from dataclasses import dataclass, field


@dataclass
class VmConst:
    tag: int
    kind: str
    value: object
    offset: int = 0


@dataclass
class VmInstruction:
    index: int
    offset: int
    raw: bytes
    slot_le: int
    scrambled_opcode: int
    operand_bytes: bytes
    comment: str = ""

    @property
    def operand_le(self) -> int:
        b = self.operand_bytes
        return b[0] | b[1] << 8 | b[2] << 16


@dataclass
class VmMethod:
    name: str
    instructions: list[VmInstruction]
    constants: list[VmConst]
    extra_ints: list[int]
    name_offset: int = 0


@dataclass
class VmFile:
    method_count: int
    methods: list[VmMethod] = field(default_factory=list)
    trailing: bytes = b""


class _R:
    __slots__ = ("buf", "pos")

    def __init__(self, buf: bytes) -> None:
        self.buf = buf
        self.pos = 0

    def u8(self) -> int:
        v = self.buf[self.pos]
        self.pos += 1
        return v

    def u16(self) -> int:
        v = struct.unpack_from(">H", self.buf, self.pos)[0]
        self.pos += 2
        return v

    def i32(self) -> int:
        v = struct.unpack_from(">i", self.buf, self.pos)[0]
        self.pos += 4
        return v

    def u32(self) -> int:
        v = struct.unpack_from(">I", self.buf, self.pos)[0]
        self.pos += 4
        return v

    def i64(self) -> int:
        v = struct.unpack_from(">q", self.buf, self.pos)[0]
        self.pos += 8
        return v

    def f32(self) -> float:
        v = struct.unpack_from(">f", self.buf, self.pos)[0]
        self.pos += 4
        return v

    def f64(self) -> float:
        v = struct.unpack_from(">d", self.buf, self.pos)[0]
        self.pos += 8
        return v

    def utf(self) -> str:
        n = self.u16()
        v = self.buf[self.pos : self.pos + n]
        self.pos += n
        return v.decode("utf-8", errors="replace")

    def take(self, n: int) -> bytes:
        v = self.buf[self.pos : self.pos + n]
        self.pos += n
        return v


def parse(data: bytes) -> VmFile:
    r = _R(data)
    method_count = r.u32()
    vf = VmFile(method_count=method_count)
    for _ in range(method_count):
        name_off = r.pos
        name = r.utf()
        ninstrs = r.u32()
        instructions = []
        for i in range(ninstrs):
            off = r.pos
            raw = r.take(4)
            slot_le = int.from_bytes(raw, "little")
            instructions.append(
                VmInstruction(
                    index=i,
                    offset=off,
                    raw=raw,
                    slot_le=slot_le,
                    scrambled_opcode=raw[3],
                    operand_bytes=raw[:3],
                )
            )
        nconsts = r.u32()
        consts: list[VmConst] = []
        for _ci in range(nconsts):
            tag_off = r.pos
            tag = r.u8()
            if tag == 0:
                consts.append(VmConst(tag, "utf", r.utf(), tag_off))
            elif tag == 1:
                consts.append(VmConst(tag, "long", r.i64(), tag_off))
            elif tag == 2:
                consts.append(VmConst(tag, "double", r.f64(), tag_off))
            elif tag == 3:
                consts.append(VmConst(tag, "float", r.f32(), tag_off))
            elif tag == 4:
                consts.append(VmConst(tag, "double", r.f64(), tag_off))
            elif tag == 5:
                consts.append(VmConst(tag, "desc", r.utf(), tag_off))
            else:
                raise ValueError(f"unknown VM constant tag {tag} at off 0x{tag_off:x}")
        nextra = r.u32()
        extra = [r.u32() for _ in range(nextra)]
        vf.methods.append(
            VmMethod(
                name=name,
                instructions=instructions,
                constants=consts,
                extra_ints=extra,
                name_offset=name_off,
            )
        )
    vf.trailing = data[r.pos :]
    return vf


def _fmt_const(c: VmConst) -> str:
    if c.kind in ("utf", "desc"):
        return f"{c.kind} {c.value!r}"
    return f"{c.kind} {c.value}"


def dump(vf: VmFile) -> str:
    out: list[str] = []
    out.append(f"methods = {vf.method_count}")
    for mi, m in enumerate(vf.methods):
        out.append("")
        out.append(f"  method[{mi}] name={m.name!r} (off=0x{m.name_offset:x})")
        out.append(f"    constants = {len(m.constants)}")
        for ci, c in enumerate(m.constants):
            out.append(f"      const[{ci:3}] (off=0x{c.offset:x}) tag={c.tag} {_fmt_const(c)}")
        if m.extra_ints:
            out.append(f"    extra ints ({len(m.extra_ints)}):")
            for i, v in enumerate(m.extra_ints):
                out.append(f"      extra[{i:3}] = {v}  (0x{v:08x})")
        out.append(f"    instructions = {len(m.instructions)}")
        for ins in m.instructions:
            comment = f"  ; {ins.comment}" if ins.comment else ""
            out.append(
                f"      pc {ins.index:4}  off=0x{ins.offset:04x}  raw={ins.raw.hex()}  op=0x{ins.scrambled_opcode:02x}  operand_le=0x{ins.operand_le:06x}{comment}"
            )
    if vf.trailing:
        out.append(f"  trailing ({len(vf.trailing)} bytes): {vf.trailing.hex()}")
    return "\n".join(out)
