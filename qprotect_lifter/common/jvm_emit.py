from __future__ import annotations
import struct


class Builder:

    def __init__(self) -> None:
        self.buf = bytearray()
        self._labels: dict[int, int] = {}
        self._patches: list[tuple[int, int, int]] = []
        self._next_label = 0

    def pos(self) -> int:
        return len(self.buf)

    def new_label(self) -> int:
        lid = self._next_label
        self._next_label += 1
        return lid

    def bind(self, label: int) -> None:
        if label in self._labels:
            raise ValueError(f"label {label} already bound")
        self._labels[label] = len(self.buf)

    def _emit(self, *bs: int) -> None:
        self.buf.extend(bs)

    def _emit_branch(self, opcode: int, label: int) -> None:
        instr_start = len(self.buf)
        self.buf.append(opcode)
        self.buf.extend(b"\x00\x00")
        self._patches.append((instr_start, len(self.buf) - 2, label))

    def raw(self, b: bytes) -> None:
        self.buf.extend(b)

    def _local(self, wide_op: int, short_base: int, n: int) -> None:
        if 0 <= n <= 3:
            self._emit(short_base + n)
        elif n < 256:
            self._emit(wide_op, n)
        else:
            self._emit(196, wide_op, n >> 8 & 255, n & 255)

    def iload(self, n: int) -> None:
        self._local(21, 26, n)

    def lload(self, n: int) -> None:
        self._local(22, 30, n)

    def fload(self, n: int) -> None:
        self._local(23, 34, n)

    def dload(self, n: int) -> None:
        self._local(24, 38, n)

    def aload(self, n: int) -> None:
        self._local(25, 42, n)

    def istore(self, n: int) -> None:
        self._local(54, 59, n)

    def lstore(self, n: int) -> None:
        self._local(55, 63, n)

    def fstore(self, n: int) -> None:
        self._local(56, 67, n)

    def dstore(self, n: int) -> None:
        self._local(57, 71, n)

    def astore(self, n: int) -> None:
        self._local(58, 75, n)

    def iconst(self, n: int) -> None:
        if -1 <= n <= 5:
            self._emit(3 + n)
        elif -128 <= n <= 127:
            self.bipush(n)
        elif -32768 <= n <= 32767:
            self.sipush(n)
        else:
            raise ValueError("iconst out of range, use ldc with Integer cp")

    def bipush(self, n: int) -> None:
        self._emit(16, n & 255)

    def sipush(self, n: int) -> None:
        self.buf.append(17)
        self.buf.extend(struct.pack(">h", n))

    def aconst_null(self) -> None:
        self._emit(1)

    def dconst_0(self) -> None:
        self._emit(14)

    def dconst_1(self) -> None:
        self._emit(15)

    def lconst_0(self) -> None:
        self._emit(9)

    def lconst_1(self) -> None:
        self._emit(10)

    def fconst(self, n: int) -> None:
        self._emit(11 + n)

    def _cp2(self, opcode: int, cp_index: int) -> None:
        self.buf.append(opcode)
        self.buf.extend(struct.pack(">H", cp_index))

    def ldc(self, cp_index: int) -> None:
        if cp_index < 256:
            self._emit(18, cp_index)
        else:
            self._cp2(19, cp_index)

    def ldc_w(self, cp_index: int) -> None:
        self._cp2(19, cp_index)

    def ldc2_w(self, cp_index: int) -> None:
        self._cp2(20, cp_index)

    def invokevirtual(self, cp_index: int) -> None:
        self._cp2(182, cp_index)

    def invokespecial(self, cp_index: int) -> None:
        self._cp2(183, cp_index)

    def invokestatic(self, cp_index: int) -> None:
        self._cp2(184, cp_index)

    def invokeinterface(self, cp_index: int, count: int) -> None:
        self._cp2(185, cp_index)
        self.buf.append(count & 255)
        self.buf.append(0)

    def invokedynamic(self, cp_index: int) -> None:
        self._cp2(186, cp_index)
        self.buf.append(0)
        self.buf.append(0)

    def new(self, cp_index: int) -> None:
        self._cp2(187, cp_index)

    def anewarray(self, cp_index: int) -> None:
        self._cp2(189, cp_index)

    def newarray(self, atype: int) -> None:
        self._emit(188, atype & 255)

    def checkcast(self, cp_index: int) -> None:
        self._cp2(192, cp_index)

    def instanceof(self, cp_index: int) -> None:
        self._cp2(193, cp_index)

    def dup(self) -> None:
        self._emit(89)

    def dup_x1(self) -> None:
        self._emit(90)

    def dup2(self) -> None:
        self._emit(92)

    def pop(self) -> None:
        self._emit(87)

    def pop2(self) -> None:
        self._emit(88)

    def swap(self) -> None:
        self._emit(95)

    def iadd(self) -> None:
        self._emit(96)

    def ladd(self) -> None:
        self._emit(97)

    def fadd(self) -> None:
        self._emit(98)

    def dadd(self) -> None:
        self._emit(99)

    def isub(self) -> None:
        self._emit(100)

    def lsub(self) -> None:
        self._emit(101)

    def fsub(self) -> None:
        self._emit(102)

    def dsub(self) -> None:
        self._emit(103)

    def imul(self) -> None:
        self._emit(104)

    def lmul(self) -> None:
        self._emit(105)

    def fmul(self) -> None:
        self._emit(106)

    def dmul(self) -> None:
        self._emit(107)

    def idiv(self) -> None:
        self._emit(108)

    def ldiv(self) -> None:
        self._emit(109)

    def fdiv(self) -> None:
        self._emit(110)

    def ddiv(self) -> None:
        self._emit(111)

    def irem(self) -> None:
        self._emit(112)

    def lrem(self) -> None:
        self._emit(113)

    def frem(self) -> None:
        self._emit(114)

    def drem(self) -> None:
        self._emit(115)

    def ineg(self) -> None:
        self._emit(116)

    def lneg(self) -> None:
        self._emit(117)

    def fneg(self) -> None:
        self._emit(118)

    def dneg(self) -> None:
        self._emit(119)

    def i2l(self) -> None:
        self._emit(133)

    def i2f(self) -> None:
        self._emit(134)

    def i2d(self) -> None:
        self._emit(135)

    def l2i(self) -> None:
        self._emit(136)

    def l2d(self) -> None:
        self._emit(138)

    def f2d(self) -> None:
        self._emit(141)

    def d2i(self) -> None:
        self._emit(142)

    def d2l(self) -> None:
        self._emit(143)

    def iaload(self) -> None:
        self._emit(46)

    def laload(self) -> None:
        self._emit(47)

    def faload(self) -> None:
        self._emit(48)

    def daload(self) -> None:
        self._emit(49)

    def aaload(self) -> None:
        self._emit(50)

    def baload(self) -> None:
        self._emit(51)

    def caload(self) -> None:
        self._emit(52)

    def saload(self) -> None:
        self._emit(53)

    def iastore(self) -> None:
        self._emit(79)

    def lastore(self) -> None:
        self._emit(80)

    def fastore(self) -> None:
        self._emit(81)

    def dastore(self) -> None:
        self._emit(82)

    def aastore(self) -> None:
        self._emit(83)

    def ireturn(self) -> None:
        self._emit(172)

    def lreturn(self) -> None:
        self._emit(173)

    def freturn(self) -> None:
        self._emit(174)

    def dreturn(self) -> None:
        self._emit(175)

    def areturn(self) -> None:
        self._emit(176)

    def ret_void(self) -> None:
        self._emit(177)

    def arraylength(self) -> None:
        self._emit(190)

    def athrow(self) -> None:
        self._emit(191)

    def getstatic(self, cp_index: int) -> None:
        self._cp2(178, cp_index)

    def putstatic(self, cp_index: int) -> None:
        self._cp2(179, cp_index)

    def getfield(self, cp_index: int) -> None:
        self._cp2(180, cp_index)

    def putfield(self, cp_index: int) -> None:
        self._cp2(181, cp_index)

    def goto(self, label: int) -> None:
        self._emit_branch(167, label)

    def if_eq(self, label: int) -> None:
        self._emit_branch(153, label)

    def if_ne(self, label: int) -> None:
        self._emit_branch(154, label)

    def if_lt(self, label: int) -> None:
        self._emit_branch(155, label)

    def if_ge(self, label: int) -> None:
        self._emit_branch(156, label)

    def if_gt(self, label: int) -> None:
        self._emit_branch(157, label)

    def if_le(self, label: int) -> None:
        self._emit_branch(158, label)

    def if_icmpeq(self, label: int) -> None:
        self._emit_branch(159, label)

    def if_icmpne(self, label: int) -> None:
        self._emit_branch(160, label)

    def if_icmplt(self, label: int) -> None:
        self._emit_branch(161, label)

    def if_icmpge(self, label: int) -> None:
        self._emit_branch(162, label)

    def if_icmpgt(self, label: int) -> None:
        self._emit_branch(163, label)

    def if_icmple(self, label: int) -> None:
        self._emit_branch(164, label)

    def if_acmpeq(self, label: int) -> None:
        self._emit_branch(165, label)

    def if_acmpne(self, label: int) -> None:
        self._emit_branch(166, label)

    def ifnull(self, label: int) -> None:
        self._emit_branch(198, label)

    def ifnonnull(self, label: int) -> None:
        self._emit_branch(199, label)

    def finish(self) -> bytes:
        for instr_start, off_pos, label in self._patches:
            if label not in self._labels:
                raise ValueError(f"label {label} never bound")
            rel = self._labels[label] - instr_start
            if not -32768 <= rel <= 32767:
                raise ValueError(f"branch offset {rel} out of i16 range; use goto_w")
            struct.pack_into(">h", self.buf, off_pos, rel)
        return bytes(self.buf)


__all__ = ["Builder"]
