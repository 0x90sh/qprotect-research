from __future__ import annotations
import argparse
import json
import struct
from dataclasses import dataclass, field
from pathlib import Path
from qprotect_lifter.common import (
    classfile,
    classwriter,
    jvm_emit,
    vm_constants,
    vm_payload,
)
from qprotect_lifter.common.jar import read_entry

GROUND_TRUTH_OPCODES: dict[int, tuple[int, str]] = {
    153: (0, "dup"),
    107: (0, "dup"),
    71: (0, "dup"),
    198: (0, "dup"),
    229: (0, "dup"),
    31: (0, "swap"),
    128: (0, "pop"),
    176: (1, "load_local"),
    148: (1, "store_local"),
    234: (1, "store_local"),
    188: (1, "store_local"),
    67: (1, "store_local"),
    255: (0, "return_void"),
    60: (0, "return_typed"),
    129: (0, "aconst_null"),
    75: (1, "bipush"),
    36: (1, "ldc"),
    114: (0, "iconst:-1"),
    112: (0, "iconst:0"),
    20: (0, "iconst:1"),
    180: (0, "iconst:2"),
    3: (0, "iconst:3"),
    181: (0, "iconst:4"),
    248: (0, "iconst:5"),
    83: (1, "ldc"),
    66: (1, "ldc"),
    215: (1, "ldc"),
    151: (1, "ldc"),
    119: (1, "ldc"),
    156: (1, "ldc"),
    219: (1, "ldc"),
    170: (1, "new"),
    127: (1, "newarray"),
    250: (0, "arraylength"),
    166: (0, "athrow"),
    53: (0, "athrow"),
    76: (1, "invoke"),
    134: (1, "invoke"),
    143: (1, "invokespecial"),
    115: (1, "invoke"),
    113: (1, "goto"),
    174: (1, "if_int"),
    102: (1, "if_int"),
    178: (1, "if_int"),
    10: (1, "if_int"),
    249: (1, "if_int"),
    90: (1, "if_int"),
    194: (1, "if_icmp"),
    54: (1, "if_icmp"),
    88: (1, "if_icmp"),
    42: (1, "if_icmp"),
    235: (1, "if_icmp"),
    246: (1, "if_icmp"),
    46: (0, "aload_array"),
    52: (0, "aload_array"),
    146: (0, "aload_array"),
    94: (0, "aload_array"),
    81: (0, "aload_array"),
    56: (0, "aload_array"),
    155: (0, "aload_array"),
    232: (0, "aload_array"),
    135: (0, "astore_array"),
    73: (0, "astore_array"),
    13: (0, "astore_array"),
    253: (0, "astore_array"),
    207: (0, "astore_array"),
    137: (0, "astore_array"),
    138: (0, "astore_array"),
    78: (0, "astore_array"),
    61: (1, "ifnull"),
    218: (0, "ibinary"),
    21: (0, "ibinary"),
    44: (0, "ibinary"),
    211: (0, "ibinary"),
    87: (0, "ibinary"),
    203: (0, "ibinary"),
    162: (2, "iinc"),
    225: (0, "iunary"),
    186: (0, "iunary"),
    175: (0, "iunary"),
    121: (0, "iunary"),
    74: (0, "iunary"),
    195: (0, "iunary"),
    190: (0, "iunary"),
    252: (0, "iunary"),
    55: (0, "iunary"),
    238: (0, "iunary"),
    184: (0, "iunary"),
    100: (0, "iunary"),
    41: (0, "lbinary"),
    59: (0, "lbinary"),
    80: (0, "lbinary"),
    202: (0, "lbinary"),
    15: (0, "lbinary"),
    208: (0, "lunary"),
    220: (0, "lunary"),
    6: (0, "fbinary"),
    157: (0, "fbinary"),
    43: (0, "fbinary"),
    12: (0, "fbinary"),
    9: (0, "fbinary"),
    69: (0, "funary"),
    45: (0, "fcmp"),
    91: (0, "fcmp"),
    98: (0, "dadd"),
    160: (0, "dsub"),
    167: (0, "dmul"),
    32: (0, "ddiv"),
    233: (0, "drem"),
    18: (0, "dunary"),
    110: (0, "dcmp"),
    120: (0, "dcmp"),
    244: (0, "monitor"),
    84: (0, "monitor"),
    158: (0, "lookupswitch"),
    63: (0, "lookupswitch"),
    30: (0, "conv:i2l"),
    126: (0, "conv:i2f"),
    72: (0, "conv:i2d"),
    125: (0, "conv:l2i"),
    251: (0, "conv:l2f"),
    236: (0, "conv:l2d"),
    213: (0, "conv:f2i"),
    223: (0, "conv:f2l"),
    50: (0, "conv:f2d"),
    57: (0, "conv:d2i"),
    86: (0, "conv:d2l"),
    124: (0, "conv:d2f"),
    243: (0, "conv:i2b"),
    214: (0, "conv:i2c"),
    5: (0, "conv:i2s"),
}


def _load_opcode_map(handler_path: Path) -> dict[int, tuple[int, str]]:
    raw = json.loads(handler_path.read_text())
    out: dict[int, tuple[int, str]] = {}
    for h in raw["handlers"]:
        byte = h["scrambled_byte"]
        if byte in GROUND_TRUTH_OPCODES:
            continue
        slots = h["operand_slots_consumed"]
        guess = (h["jvm_opcode_guess"] or "").lower()
        if slots > 4:
            out[byte] = (0, "unmapped")
            continue
        if "default/abort" in guess:
            out[byte] = (0, "unmapped")
        else:
            out[byte] = (slots, "unmapped")
    for byte, entry in GROUND_TRUTH_OPCODES.items():
        out[byte] = entry
    return out


_OPCODE_MAP_PATH = Path(__file__).resolve().parent.parent / "artifacts" / "opcode_handlers.json"
OPCODE_MAP = _load_opcode_map(_OPCODE_MAP_PATH)


def _desc_to_local_types(descriptor: str, is_static: bool) -> list[str]:
    types: list[str] = []
    if not is_static:
        types.append("L")
    args, _rest = descriptor[1:].split(")", 1)
    i = 0
    while i < len(args):
        c = args[i]
        if c == "[":
            j = i
            while args[j] == "[":
                j += 1
            if args[j] == "L":
                j = args.index(";", j)
            types.append("L")
            i = j + 1
        elif c == "L":
            j = args.index(";", i)
            types.append("L")
            i = j + 1
        elif c == "D":
            types.append("D")
            types.append("_")
            i += 1
        elif c == "J":
            types.append("J")
            types.append("_")
            i += 1
        elif c == "F":
            types.append("F")
            i += 1
        else:
            types.append("I")
            i += 1
    return types


def _return_kind(descriptor: str) -> str:
    rt = descriptor.rsplit(")", 1)[1]
    if rt == "V":
        return "V"
    if rt in ("I", "B", "S", "C", "Z"):
        return "I"
    if rt == "J":
        return "J"
    if rt == "F":
        return "F"
    if rt == "D":
        return "D"
    return "L"


def _descriptor_arg_count(desc: str) -> int:
    args, _ = desc[1:].split(")", 1)
    i = 0
    n = 0
    while i < len(args):
        c = args[i]
        if c == "[":
            j = i
            while args[j] == "[":
                j += 1
            if args[j] == "L":
                j = args.index(";", j)
            n += 1
            i = j + 1
        elif c == "L":
            j = args.index(";", i)
            n += 1
            i = j + 1
        elif c in ("D", "J"):
            n += 2
            i += 1
        else:
            n += 1
            i += 1
    return n


def _field_type_letter(desc: str) -> str:
    c = desc[0]
    if c == "[":
        if len(desc) >= 2 and desc[1] in ("I", "J", "F", "D", "Z", "B", "C", "S"):
            return "L[" + desc[1]
        return "L"
    if c == "L":
        return "L"
    if c == "D":
        return "D"
    if c == "J":
        return "J"
    if c == "F":
        return "F"
    return "I"


def _add_const_to_cp(cp: classwriter.Cp, decoded: object) -> tuple[int, str]:
    if isinstance(decoded, vm_constants.VmClassRef):
        return (cp.add_class(decoded.cls), "class")
    if isinstance(decoded, vm_constants.VmMethodRef):
        if decoded.is_interface:
            return (
                cp.add_interface_methodref(decoded.owner, decoded.name, decoded.desc),
                "imethod",
            )
        return (cp.add_methodref(decoded.owner, decoded.name, decoded.desc), "method")
    if isinstance(decoded, vm_constants.VmFieldRef):
        return (cp.add_fieldref(decoded.owner, decoded.name, decoded.desc), "field")
    if isinstance(decoded, vm_constants.VmStringLdc):
        return (cp.add_string(decoded.value), "string")
    if isinstance(decoded, vm_constants.VmTypeLdc):
        return (cp.add_class(decoded.cls), "class")
    if isinstance(decoded, vm_constants.VmPrim):
        if decoded.kind == "int":
            return (cp.add_integer(int(decoded.value)), "integer")
        if decoded.kind == "long":
            return (cp.add_long(int(decoded.value)), "long")
        if decoded.kind == "float":
            return (cp.add_float(float(decoded.value)), "float")
        if decoded.kind == "double":
            return (cp.add_double(float(decoded.value)), "double")
    raise ValueError(f"unsupported decoded constant: {decoded!r}")


def _method_handle_kind(sub_tag: int, name: str) -> int:
    if 1 <= sub_tag <= 4:
        return sub_tag
    if sub_tag == 5:
        return 5
    if sub_tag == 6:
        return 6
    if sub_tag == 7:
        return 7
    if sub_tag == 8:
        return 8
    if sub_tag == 9:
        return 9
    if sub_tag == 10:
        return 8 if name == "<init>" else 7
    return 6


def _add_bootstrap_method(
    cp: classwriter.Cp,
    bootstrap_methods: list[tuple[int, list[int]]],
    indy: vm_constants.VmInvokeDynamic,
) -> int:
    bh = indy.bootstrap
    if isinstance(bh, vm_constants.VmMethodHandle):
        mh_kind = _method_handle_kind(bh.sub_tag, bh.name)
        if mh_kind == 9:
            ref_cp = cp.add_interface_methodref(bh.owner, bh.name, bh.desc)
        else:
            ref_cp = cp.add_methodref(bh.owner, bh.name, bh.desc)
        handle_cp = cp.add_method_handle(mh_kind, ref_cp)
    elif isinstance(bh, vm_constants.VmMethodRef):
        ref_cp = cp.add_methodref(bh.owner, bh.name, bh.desc)
        handle_cp = cp.add_method_handle(6, ref_cp)
    else:
        ref_cp = cp.add_methodref(
            "java/lang/invoke/LambdaMetafactory",
            "metafactory",
            "(Ljava/lang/invoke/MethodHandles$Lookup;Ljava/lang/String;Ljava/lang/invoke/MethodType;Ljava/lang/invoke/MethodType;Ljava/lang/invoke/MethodHandle;Ljava/lang/invoke/MethodType;)Ljava/lang/invoke/CallSite;",
        )
        handle_cp = cp.add_method_handle(6, ref_cp)
    arg_cps: list[int] = []
    for arg in indy.bootstrap_args:
        if isinstance(arg, vm_constants.VmMethodType):
            arg_cps.append(cp.add_method_type(arg.desc))
        elif isinstance(arg, vm_constants.VmTypeLdc):
            arg_cps.append(cp.add_class(arg.cls))
        elif isinstance(arg, vm_constants.VmMethodHandle):
            sub_kind = _method_handle_kind(arg.sub_tag, arg.name)
            if sub_kind == 9:
                aref = cp.add_interface_methodref(arg.owner, arg.name, arg.desc)
            elif sub_kind in (5, 6, 7, 8):
                aref = cp.add_methodref(arg.owner, arg.name, arg.desc)
            else:
                aref = cp.add_fieldref(arg.owner, arg.name, arg.desc)
            arg_cps.append(cp.add_method_handle(sub_kind, aref))
        elif isinstance(arg, vm_constants.VmStringLdc):
            arg_cps.append(cp.add_string(arg.value))
        elif isinstance(arg, vm_constants.VmClassRef):
            arg_cps.append(cp.add_class(arg.cls))
        elif isinstance(arg, vm_constants.VmPrim):
            if arg.kind == "int":
                arg_cps.append(cp.add_integer(int(arg.value)))
            elif arg.kind == "long":
                arg_cps.append(cp.add_long(int(arg.value)))
            elif arg.kind == "float":
                arg_cps.append(cp.add_float(float(arg.value)))
            else:
                arg_cps.append(cp.add_double(float(arg.value)))
        else:
            arg_cps.append(cp.add_string(repr(arg)))
    key = (handle_cp, tuple(arg_cps))
    for i, (mh, args) in enumerate(bootstrap_methods):
        if mh == handle_cp and tuple(args) == key[1]:
            return i
    bootstrap_methods.append((handle_cp, arg_cps))
    return len(bootstrap_methods) - 1


def _invoke_kind_from_subtag(sub_tag: int) -> str:
    if sub_tag == 5:
        return "virtual"
    if sub_tag == 6:
        return "static"
    if sub_tag == 7:
        return "special"
    if sub_tag == 9:
        return "interface"
    if sub_tag == 10:
        return "special"
    return "virtual"


def _field_kind_from_subtag(sub_tag: int) -> str:
    if sub_tag == 1:
        return "getstatic"
    if sub_tag == 2:
        return "putstatic"
    if sub_tag == 3:
        return "getfield"
    if sub_tag == 4:
        return "putfield"
    return "getstatic"


def _emit_load(b: jvm_emit.Builder, t: str, slot: int) -> None:
    if t == "I":
        b.iload(slot)
    elif t == "J":
        b.lload(slot)
    elif t == "F":
        b.fload(slot)
    elif t == "D":
        b.dload(slot)
    else:
        b.aload(slot)


def _emit_store(b: jvm_emit.Builder, t: str, slot: int) -> None:
    if t == "I":
        b.istore(slot)
    elif t == "J":
        b.lstore(slot)
    elif t == "F":
        b.fstore(slot)
    elif t == "D":
        b.dstore(slot)
    else:
        b.astore(slot)


def _array_element(token: str) -> str:
    if token.startswith("L[") and len(token) >= 3:
        c = token[2]
        if c in ("I", "J", "F", "D", "Z", "B", "C", "S"):
            return c
        return "L"
    return "?"


def _emit_array_load(b: jvm_emit.Builder, elem: str) -> str:
    if elem == "I":
        b.iaload()
        return "I"
    if elem == "J":
        b.laload()
        return "J"
    if elem == "F":
        b.faload()
        return "F"
    if elem == "D":
        b.daload()
        return "D"
    if elem == "Z" or elem == "B":
        b.baload()
        return "I"
    if elem == "C":
        b.caload()
        return "I"
    if elem == "S":
        b.saload()
        return "I"
    b.aaload()
    return "L"


def _emit_array_store(b: jvm_emit.Builder, elem: str) -> None:
    if elem == "I":
        b.iastore()
        return
    if elem == "J":
        b.lastore()
        return
    if elem == "F":
        b.fastore()
        return
    if elem == "D":
        b.dastore()
        return
    if elem in ("Z", "B"):
        b._emit(84)
        return
    if elem == "C":
        b._emit(85)
        return
    if elem == "S":
        b._emit(86)
        return
    b.aastore()


def _atype_to_elem(atype: int) -> str:
    table = {4: "Z", 5: "C", 6: "F", 7: "D", 8: "B", 9: "S", 10: "I", 11: "J"}
    return table.get(atype, "I")


def _pop_invoke_args(stack: list[str], desc: str, has_receiver: bool) -> None:
    n = _descriptor_arg_count(desc) + (1 if has_receiver else 0)
    for _ in range(n):
        if stack:
            stack.pop()


def _push_return(stack: list[str], desc: str) -> None:
    rt = desc.rsplit(")", 1)[1]
    if rt == "V":
        return
    if rt in ("I", "B", "S", "C", "Z"):
        stack.append("I")
    elif rt == "J":
        stack.append("J")
        stack.append("_")
    elif rt == "F":
        stack.append("F")
    elif rt == "D":
        stack.append("D")
        stack.append("_")
    else:
        stack.append("L")


def _stack_pop_n(stack: list[str], n: int) -> None:
    for _ in range(n):
        if stack:
            stack.pop()


@dataclass
class LiftResult:
    class_name: str
    bytes: bytes
    skipped_methods: list[tuple[str, str, str]] = field(default_factory=list)
    lifted_methods: list[tuple[str, str]] = field(default_factory=list)
    stub_methods: list[tuple[str, str, str]] = field(default_factory=list)


def _lift_method(
    vm_method: vm_payload.VmMethod,
    stub: classfile.Method,
    owner: str,
    super_class: str,
    cp: classwriter.Cp,
    separator: str,
    secondary_sep: str | None,
    bootstrap_methods: list[tuple[int, list[int]]],
) -> tuple[bytes, int, int, list[tuple[int, int, int, int]], str | None]:
    decoded_consts = [vm_constants.decode(c, separator, secondary_separator=secondary_sep) for c in vm_method.constants]
    is_static = bool(stub.access & 8)
    is_init = stub.name == "<init>"
    locals_types = _desc_to_local_types(stub.descriptor, is_static)
    while len(locals_types) < 64:
        locals_types.append("?")
    instructions = vm_method.instructions
    n = len(instructions)
    b = jvm_emit.Builder()
    labels: dict[int, int] = {}

    def label_for(slot: int) -> int:
        lid = labels.get(slot)
        if lid is None:
            lid = b.new_label()
            labels[slot] = lid
        return lid

    branch_targets: set[int] = set()
    branch_tags = {"goto", "ifnull", "if_int", "if_icmp"}
    i = 0
    while i < n:
        op = instructions[i].scrambled_opcode
        entry = OPCODE_MAP.get(op)
        if entry is None or entry[1] == "unmapped":
            return (b"", 0, 0, [], f"0x{op:02x}")
        slots, sem = entry
        if sem == "lookupswitch":
            if i + 2 >= n:
                return (b"", 0, 0, [], f"0x{op:02x}")
            default_target = int.from_bytes(instructions[i + 1].raw, "big", signed=False)
            ncases = int.from_bytes(instructions[i + 2].raw, "big", signed=False)
            branch_targets.add(default_target)
            for k in range(ncases):
                tgt_pc = i + 3 + 2 * k + 1
                if tgt_pc >= n:
                    return (b"", 0, 0, [], f"0x{op:02x}")
                tgt = int.from_bytes(instructions[tgt_pc].raw, "big", signed=False)
                branch_targets.add(tgt)
            i += 3 + 2 * ncases
            continue
        if sem in branch_tags:
            if i + 1 < n:
                tgt = int.from_bytes(instructions[i + 1].raw, "big", signed=False)
                branch_targets.add(tgt)
        i += 1 + slots
    for tgt in branch_targets:
        label_for(tgt)
    extra = vm_method.extra_ints
    exception_entries: list[tuple[int, int, int, int]] = []
    if len(extra) and len(extra) % 4 == 0:
        for k in range(0, len(extra), 4):
            sp, ep, hp, cls_ci = (extra[k], extra[k + 1], extra[k + 2], extra[k + 3])
            label_for(sp)
            label_for(ep)
            label_for(hp)
            exception_entries.append((sp, ep, hp, cls_ci))

    def _body_starts_with_super_call() -> bool:
        if n < 3:
            return False
        ins0 = instructions[0]
        ins2 = instructions[2] if instructions[1].index == 0 else None
        for k in range(0, min(n, 6)):
            ins = instructions[k]
            ent = OPCODE_MAP.get(ins.scrambled_opcode)
            if ent and ent[1] == "invokespecial":
                operand = int.from_bytes(instructions[k + 1].raw, "big") if k + 1 < n else 0
                if operand < len(decoded_consts):
                    d = decoded_consts[operand]
                    if isinstance(d, vm_constants.VmMethodRef) and d.name == "<init>":
                        return True
        return False

    if is_init and (not _body_starts_with_super_call()):
        super_idx = cp.add_methodref(super_class, "<init>", "()V")
        b.aload(0)
        b.invokespecial(super_idx)
    slot_to_jvm_offset: dict[int, int] = {}
    stack: list[str] = []
    max_stack = 0
    max_locals = len(_desc_to_local_types(stub.descriptor, is_static))
    lookupswitch_patches: list[tuple[int, int, int, list[tuple[int, int]]]] = []

    def maybe_bind(slot: int) -> None:
        if slot in labels:
            try:
                b.bind(labels[slot])
            except ValueError:
                pass

    i = 0
    while i < n:
        slot_to_jvm_offset[i] = b.pos()
        maybe_bind(i)
        ins = instructions[i]
        op = ins.scrambled_opcode
        entry = OPCODE_MAP.get(op)
        if entry is None:
            return (b"", 0, 0, [], f"0x{op:02x}")
        slots, sem = entry
        operand_value = 0
        if slots == 1 and i + 1 < n:
            operand_value = int.from_bytes(instructions[i + 1].raw, "big", signed=False)
        try:
            if sem == "unmapped":
                return (b"", 0, 0, [], f"0x{op:02x}")
            elif sem == "dup":
                top = stack[-1] if stack else "L"
                if top in ("D", "J", "_"):
                    b.dup2()
                    if len(stack) >= 2:
                        a, c = (stack[-2], stack[-1])
                        stack.append(a)
                        stack.append(c)
                else:
                    b.dup()
                    stack.append(top)
            elif sem == "swap":
                b.swap()
                if len(stack) >= 2:
                    stack[-1], stack[-2] = (stack[-2], stack[-1])
            elif sem == "pop":
                top = stack[-1] if stack else "I"
                if top in ("D", "J", "_"):
                    b.pop2()
                    _stack_pop_n(stack, 2)
                else:
                    b.pop()
                    _stack_pop_n(stack, 1)
            elif sem == "aconst_null":
                b.aconst_null()
                stack.append("L")
            elif sem.startswith("iconst:"):
                v = int(sem.split(":", 1)[1])
                if -1 <= v <= 5:
                    b.iconst(v)
                elif -128 <= v <= 127:
                    b.bipush(v)
                else:
                    b.sipush(v)
                stack.append("I")
            elif sem == "bipush":
                v = operand_value
                if v & 2147483648:
                    v -= 4294967296
                if -1 <= v <= 5:
                    b.iconst(v)
                elif -128 <= v <= 127:
                    b.bipush(v)
                elif -32768 <= v <= 32767:
                    b.sipush(v)
                else:
                    b.ldc(cp.add_integer(v))
                stack.append("I")
            elif sem == "new":
                decoded = decoded_consts[operand_value]
                cp_idx, _ = _add_const_to_cp(cp, decoded)
                b.new(cp_idx)
                stack.append("L")
            elif sem == "invokespecial":
                decoded = decoded_consts[operand_value]
                cp_idx, _ = _add_const_to_cp(cp, decoded)
                _pop_invoke_args(stack, decoded.desc, has_receiver=True)
                b.invokespecial(cp_idx)
                _push_return(stack, decoded.desc)
            elif sem == "invoke":
                decoded = decoded_consts[operand_value]
                if isinstance(decoded, vm_constants.VmInvokeDynamic):
                    bsm_idx = _add_bootstrap_method(cp, bootstrap_methods, decoded)
                    indy_cp = cp.add_invokedynamic(bsm_idx, decoded.name, decoded.desc)
                    _pop_invoke_args(stack, decoded.desc, has_receiver=False)
                    b.invokedynamic(indy_cp)
                    _push_return(stack, decoded.desc)
                elif isinstance(decoded, vm_constants.VmMethodRef):
                    kind = _invoke_kind_from_subtag(decoded.sub_tag)
                    cp_idx, _ = _add_const_to_cp(cp, decoded)
                    has_receiver = kind != "static"
                    _pop_invoke_args(stack, decoded.desc, has_receiver=has_receiver)
                    if kind == "virtual":
                        b.invokevirtual(cp_idx)
                    elif kind == "static":
                        b.invokestatic(cp_idx)
                    elif kind == "special":
                        b.invokespecial(cp_idx)
                    else:
                        count = _descriptor_arg_count(decoded.desc) + 1
                        b.invokeinterface(cp_idx, count)
                    _push_return(stack, decoded.desc)
                else:
                    return (b"", 0, 0, [], f"0x{op:02x}")
            elif sem == "load_local":
                slot = operand_value
                t = locals_types[slot] if slot < len(locals_types) else "L"
                if t == "_" and slot > 0:
                    t = locals_types[slot - 1]
                if t == "?":
                    t = "L"
                _emit_load(b, t, slot)
                if t in ("D", "J"):
                    stack.append(t)
                    stack.append("_")
                else:
                    stack.append(t)
            elif sem == "store_local":
                slot = operand_value
                top = stack[-1] if stack else "L"
                if top == "_" and len(stack) >= 2:
                    top = stack[-2]
                t = top if top != "?" else "L"
                _emit_store(b, t, slot)
                while len(locals_types) <= slot + 1:
                    locals_types.append("?")
                locals_types[slot] = t
                if t in ("D", "J"):
                    locals_types[slot + 1] = "_"
                    if slot + 2 > max_locals:
                        max_locals = slot + 2
                    _stack_pop_n(stack, 2)
                else:
                    if slot + 1 > max_locals:
                        max_locals = slot + 1
                    _stack_pop_n(stack, 1)
            elif sem == "return_void":
                b.ret_void()
            elif sem == "return_typed":
                rk = _return_kind(stub.descriptor)
                if rk == "I":
                    b.ireturn()
                elif rk == "J":
                    b.lreturn()
                elif rk == "F":
                    b.freturn()
                elif rk == "D":
                    b.dreturn()
                elif rk == "L":
                    b.areturn()
                else:
                    b.ret_void()
                stack.clear()
            elif sem == "ibinary":
                b.iadd()
                _stack_pop_n(stack, 2)
                stack.append("I")
            elif sem == "lbinary":
                b.ladd()
                _stack_pop_n(stack, 4)
                stack.append("J")
                stack.append("_")
            elif sem == "fbinary":
                b.fadd()
                _stack_pop_n(stack, 2)
                stack.append("F")
            elif sem in ("dadd", "dsub", "dmul", "ddiv", "drem"):
                under = stack[-3] if len(stack) >= 3 else "D"
                ops_double = {
                    "dadd": 99,
                    "dsub": 103,
                    "dmul": 107,
                    "ddiv": 111,
                    "drem": 115,
                }
                ops_long = {
                    "dadd": 97,
                    "dsub": 101,
                    "dmul": 105,
                    "ddiv": 109,
                    "drem": 113,
                }
                if under == "J":
                    b._emit(ops_long[sem])
                    _stack_pop_n(stack, 4)
                    stack.append("J")
                    stack.append("_")
                else:
                    b._emit(ops_double[sem])
                    _stack_pop_n(stack, 4)
                    stack.append("D")
                    stack.append("_")
            elif sem == "iinc":
                slot = operand_value
                delta = 1
                if i + 2 < n:
                    delta_raw = int.from_bytes(instructions[i + 2].raw, "big", signed=False)
                    if delta_raw & 2147483648:
                        delta_raw -= 4294967296
                    delta = max(-128, min(127, delta_raw))
                b._emit(132, slot & 255, delta & 255)
            elif sem.startswith("conv:"):
                kind = sem.split(":", 1)[1]
                op_map = {
                    "i2l": (133, "I", "J"),
                    "i2f": (134, "I", "F"),
                    "i2d": (135, "I", "D"),
                    "l2i": (136, "J", "I"),
                    "l2f": (137, "J", "F"),
                    "l2d": (138, "J", "D"),
                    "f2i": (139, "F", "I"),
                    "f2l": (140, "F", "J"),
                    "f2d": (141, "F", "D"),
                    "d2i": (142, "D", "I"),
                    "d2l": (143, "D", "J"),
                    "d2f": (144, "D", "F"),
                    "i2b": (145, "I", "I"),
                    "i2c": (146, "I", "I"),
                    "i2s": (147, "I", "I"),
                }
                opcode, src_t, dst_t = op_map[kind]
                b._emit(opcode)
                if src_t in ("J", "D"):
                    _stack_pop_n(stack, 2)
                else:
                    _stack_pop_n(stack, 1)
                if dst_t in ("J", "D"):
                    stack.append(dst_t)
                    stack.append("_")
                else:
                    stack.append(dst_t)
            elif sem == "iunary":
                b.ineg()
            elif sem == "lunary":
                b.lneg()
            elif sem == "funary":
                b.fneg()
            elif sem == "dunary":
                b.dneg()
            elif sem == "fcmp":
                b._emit(149)
                _stack_pop_n(stack, 2)
                stack.append("I")
            elif sem == "dcmp":
                under = stack[-3] if len(stack) >= 3 else "D"
                if under == "J":
                    b._emit(148)
                else:
                    b._emit(151)
                _stack_pop_n(stack, 4)
                stack.append("I")
            elif sem == "ldc":
                decoded = decoded_consts[operand_value]
                cp_idx, kind = _add_const_to_cp(cp, decoded)
                if isinstance(decoded, vm_constants.VmFieldRef):
                    fk = _field_kind_from_subtag(decoded.sub_tag)
                    flet = _field_type_letter(decoded.desc)
                    if fk == "getstatic":
                        b.getstatic(cp_idx)
                        if flet in ("D", "J"):
                            stack.append(flet)
                            stack.append("_")
                        else:
                            stack.append(flet if flet != "I" else "I")
                    elif fk == "putstatic":
                        b.putstatic(cp_idx)
                        if flet in ("D", "J"):
                            _stack_pop_n(stack, 2)
                        else:
                            _stack_pop_n(stack, 1)
                    elif fk == "getfield":
                        b.getfield(cp_idx)
                        _stack_pop_n(stack, 1)
                        if flet in ("D", "J"):
                            stack.append(flet)
                            stack.append("_")
                        else:
                            stack.append(flet)
                    else:
                        b.putfield(cp_idx)
                        if flet in ("D", "J"):
                            _stack_pop_n(stack, 3)
                        else:
                            _stack_pop_n(stack, 2)
                elif kind in ("long", "double"):
                    b.ldc2_w(cp_idx)
                    stack.append("D" if kind == "double" else "J")
                    stack.append("_")
                elif isinstance(decoded, vm_constants.VmClassRef) or kind == "class":
                    if cp_idx < 256:
                        b.ldc(cp_idx)
                    else:
                        b.ldc_w(cp_idx)
                    stack.append("L")
                elif kind == "string":
                    if cp_idx < 256:
                        b.ldc(cp_idx)
                    else:
                        b.ldc_w(cp_idx)
                    stack.append("L")
                elif kind == "integer":
                    if cp_idx < 256:
                        b.ldc(cp_idx)
                    else:
                        b.ldc_w(cp_idx)
                    stack.append("I")
                elif kind == "float":
                    if cp_idx < 256:
                        b.ldc(cp_idx)
                    else:
                        b.ldc_w(cp_idx)
                    stack.append("F")
                elif isinstance(decoded, vm_constants.VmMethodRef):
                    return (b"", 0, 0, [], f"0x{op:02x}")
                else:
                    return (b"", 0, 0, [], f"0x{op:02x}")
            elif sem == "newarray":
                atype = operand_value & 255
                if atype < 4 or atype > 11:
                    atype = 10
                _stack_pop_n(stack, 1)
                b.newarray(atype)
                stack.append("L[" + _atype_to_elem(atype))
            elif sem == "arraylength":
                b.arraylength()
                _stack_pop_n(stack, 1)
                stack.append("I")
            elif sem == "athrow":
                b.athrow()
                stack.clear()
            elif sem == "monitor":
                _stack_pop_n(stack, 1)
                b._emit(194)
            elif sem == "goto":
                target = operand_value
                b.goto(label_for(target))
            elif sem == "ifnull":
                target = operand_value
                _stack_pop_n(stack, 1)
                b.ifnull(label_for(target))
            elif sem == "if_int":
                target = operand_value
                _stack_pop_n(stack, 1)
                b.if_ne(label_for(target))
            elif sem == "if_icmp":
                target = operand_value
                _stack_pop_n(stack, 2)
                b.if_icmpne(label_for(target))
            elif sem == "aload_array":
                arr_token = stack[-2] if len(stack) >= 2 else "L"
                _stack_pop_n(stack, 2)
                elem = _array_element(arr_token)
                if elem == "?":
                    elem = "I"
                pushed = _emit_array_load(b, elem)
                if pushed in ("D", "J"):
                    stack.append(pushed)
                    stack.append("_")
                else:
                    stack.append(pushed)
            elif sem == "astore_array":
                top = stack[-1] if stack else "I"
                if top == "_":
                    val_t = stack[-2] if len(stack) >= 2 else "J"
                    _stack_pop_n(stack, 4)
                    _emit_array_store(b, val_t)
                else:
                    val_t = top if top != "?" else "I"
                    _stack_pop_n(stack, 3)
                    _emit_array_store(b, val_t)
            elif sem == "lookupswitch":
                if i + 2 >= n:
                    return (b"", 0, 0, [], f"0x{op:02x}")
                default_target = int.from_bytes(instructions[i + 1].raw, "big", signed=False)
                ncases = int.from_bytes(instructions[i + 2].raw, "big", signed=False)
                pairs: list[tuple[int, int]] = []
                for k in range(ncases):
                    key_pc = i + 3 + 2 * k
                    tgt_pc = key_pc + 1
                    if tgt_pc >= n:
                        return (b"", 0, 0, [], f"0x{op:02x}")
                    key = int.from_bytes(instructions[key_pc].raw, "big", signed=True)
                    tgt = int.from_bytes(instructions[tgt_pc].raw, "big", signed=False)
                    pairs.append((key, tgt))
                pairs.sort(key=lambda kv: kv[0])
                _stack_pop_n(stack, 1)
                cur_pc = b.pos()
                b._emit(171)
                pad = (4 - (cur_pc + 1) % 4) % 4
                for _ in range(pad):
                    b._emit(0)
                default_off_pos = b.pos()
                b.raw(b"\x00\x00\x00\x00")
                b.raw(struct.pack(">I", ncases))
                pair_off_positions: list[tuple[int, int]] = []
                for key, _tgt in pairs:
                    b.raw(struct.pack(">i", key))
                    pair_off_positions.append((b.pos(), _tgt))
                    b.raw(b"\x00\x00\x00\x00")
                lookupswitch_patches.append((cur_pc, default_off_pos, default_target, pair_off_positions))
                i += 3 + 2 * ncases
                continue
            else:
                return (b"", 0, 0, [], f"0x{op:02x}")
        except Exception:
            return (b"", 0, 0, [], f"0x{op:02x}")
        if len(stack) > max_stack:
            max_stack = len(stack)
        i += 1 + slots
    end_label_slot = n
    if end_label_slot in labels:
        try:
            b.bind(labels[end_label_slot])
        except ValueError:
            pass
        slot_to_jvm_offset[end_label_slot] = b.pos()
    for slot, lid in labels.items():
        if slot not in slot_to_jvm_offset:
            try:
                b.bind(lid)
            except ValueError:
                pass
            slot_to_jvm_offset[slot] = b.pos()
    code = bytearray(b.finish())
    for (
        ls_start,
        default_off_pos,
        default_vm_tgt,
        pair_pos_targets,
    ) in lookupswitch_patches:

        def _resolve(vm_tgt: int) -> int:
            if vm_tgt in slot_to_jvm_offset:
                return slot_to_jvm_offset[vm_tgt] - ls_start
            return len(code) - ls_start

        struct.pack_into(">i", code, default_off_pos, _resolve(default_vm_tgt))
        for case_pos, case_vm_tgt in pair_pos_targets:
            struct.pack_into(">i", code, case_pos, _resolve(case_vm_tgt))
    code = bytes(code)
    jvm_exception_table: list[tuple[int, int, int, int]] = []
    for sp, ep, hp, cls_ci in exception_entries:
        if sp not in slot_to_jvm_offset or hp not in slot_to_jvm_offset:
            continue
        end_off = slot_to_jvm_offset.get(ep, len(code))
        try:
            decoded_cls = decoded_consts[cls_ci]
        except IndexError:
            continue
        if isinstance(decoded_cls, vm_constants.VmClassRef):
            cls_cp = cp.add_class(decoded_cls.cls)
        elif isinstance(decoded_cls, vm_constants.VmStringLdc):
            cls_cp = cp.add_class(decoded_cls.value)
        else:
            cls_cp = 0
        jvm_exception_table.append((slot_to_jvm_offset[sp], end_off, slot_to_jvm_offset[hp], cls_cp))
    return (
        code,
        max(max_stack, 2),
        max(max_locals, len(_desc_to_local_types(stub.descriptor, is_static))),
        jvm_exception_table,
        None,
    )


def _build_stub_body(cp: classwriter.Cp, descriptor: str) -> tuple[bytes, int]:
    b = jvm_emit.Builder()
    rk = _return_kind(descriptor)
    if rk == "V":
        b.ret_void()
        return (b.finish(), 0)
    if rk == "I":
        b.iconst(0)
        b.ireturn()
        return (b.finish(), 1)
    if rk == "J":
        b.lconst_0()
        b.lreturn()
        return (b.finish(), 2)
    if rk == "F":
        b.fconst(0)
        b.freturn()
        return (b.finish(), 1)
    if rk == "D":
        b.dconst_0()
        b.dreturn()
        return (b.finish(), 2)
    b.aconst_null()
    b.areturn()
    return (b.finish(), 1)


def _separator_score(vf: vm_payload.VmFile, separator: str) -> int:
    if not separator:
        return 0
    good = 0
    for m in vf.methods:
        for c in m.constants:
            if c.tag != 0 or not isinstance(c.value, str):
                continue
            decoded = vm_constants.decode(c, separator)
            if not isinstance(decoded, (vm_constants.VmStringLdc, vm_constants.VmUnknown)):
                good += 1
    return good


def lift_class(fqdn: str, classfile_bytes: bytes, vmraw_bytes: bytes, separator: str) -> LiftResult:
    vf = vm_payload.parse(vmraw_bytes)
    candidates = [separator] if separator else []
    if "It8dVA" not in candidates:
        candidates.append("It8dVA")
    best = max(candidates, key=lambda s: _separator_score(vf, s))
    separator = best
    secondary = vm_constants.detect_secondary_separator(vf, separator) if separator else None
    cf = classfile.parse(classfile_bytes)
    cp = classwriter.Cp(cf.constant_pool)
    super_class = cf.super_class or "java/lang/Object"
    result = LiftResult(class_name=fqdn, bytes=b"")
    stubs_by_suffix: dict[str, classfile.Method] = {}
    clinit_vm_name: str | None = None
    for m in cf.methods:
        mid = _extract_method_id(cf, m)
        if m.name == "<clinit>":
            if mid:
                clinit_vm_name = mid
            continue
        stubs_by_suffix[mid] = m
    synth_clinit: classfile.Method | None = None
    if clinit_vm_name:
        synth_clinit = classfile.Method(access=8, name="<clinit>", descriptor="()V", attributes=[])
        stubs_by_suffix[clinit_vm_name] = synth_clinit
    bootstrap_methods: list[tuple[int, list[int]]] = []
    for vm_m in vf.methods:
        stub = stubs_by_suffix.get(vm_m.name)
        if stub is None:
            result.skipped_methods.append((vm_m.name, vm_m.name, "no matching stub"))
            continue
        code_bytes, max_stack, max_locals, exc_table, unmapped = _lift_method(
            vm_m,
            stub,
            cf.this_class,
            super_class,
            cp,
            separator,
            secondary,
            bootstrap_methods,
        )
        if unmapped is not None:
            stub_bytes, stub_max_stack = _build_stub_body(cp, stub.descriptor)
            local_count = len(_desc_to_local_types(stub.descriptor, bool(stub.access & 8)))
            code_attr = classwriter.build_code(max(stub_max_stack, 1), max(local_count, 1), stub_bytes)
            new_attrs = [a for a in stub.attributes if a.name != "Code"]
            new_attrs.append(classfile.Attribute("Code", code_attr))
            stub.attributes = new_attrs
            result.stub_methods.append((stub.name, vm_m.name, unmapped))
            continue
        code_attr = classwriter.build_code(max_stack, max_locals, code_bytes, exception_table=tuple(exc_table))
        new_attrs = [a for a in stub.attributes if a.name != "Code"]
        new_attrs.append(classfile.Attribute("Code", code_attr))
        stub.attributes = new_attrs
        result.lifted_methods.append((stub.name, vm_m.name))
    cf.methods = [m for m in cf.methods if m.name != "<clinit>"]
    if synth_clinit is not None and synth_clinit.attributes:
        cf.methods.append(synth_clinit)
    if bootstrap_methods:
        data = bytearray()
        data += struct.pack(">H", len(bootstrap_methods))
        for mh_cp, args in bootstrap_methods:
            data += struct.pack(">HH", mh_cp, len(args))
            for a in args:
                data += struct.pack(">H", a)
        new_attrs = [a for a in cf.attributes if a.name != "BootstrapMethods"]
        new_attrs.append(classfile.Attribute("BootstrapMethods", bytes(data)))
        cf.attributes = new_attrs
    cf.constant_pool = cp.entries
    target_major = 51 if bootstrap_methods else 50
    out_bytes = classwriter.serialize_classfile(cf)
    out_bytes = classwriter.downgrade_major_version(out_bytes, target_major)
    result.bytes = out_bytes
    return result


def _extract_method_id(cf: classfile.Classfile, method: classfile.Method) -> str:
    from qprotect_lifter.common.bytecode import iter_instructions

    code = method.code()
    if not code:
        return ""
    last_str: str | None = None
    for _off, op, ops in iter_instructions(code):
        if op == 18:
            idx = ops[0]
            e = cf.constant_pool[idx]
            if e is not None and e.tag == classfile.CP_STRING:
                last_str = cf.cp_utf8(e.raw[0])
        elif op == 19:
            idx = struct.unpack(">H", ops)[0]
            e = cf.constant_pool[idx]
            if e is not None and e.tag == classfile.CP_STRING:
                last_str = cf.cp_utf8(e.raw[0])
        elif op == 184:
            try:
                owner, name, _ = cf.cp_ref(struct.unpack(">H", ops)[0])
            except classfile.ClassfileError:
                continue
            if owner == "dev/mdma/qprotect/runtime/VM" and name == "run" and last_str and ("/" in last_str):
                return last_str.split("/", 1)[1]
    return ""


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("jar", type=Path)
    p.add_argument("--class-name", required=True)
    p.add_argument("--decrypted", type=Path, default=Path("artifacts/decrypted"))
    p.add_argument("--out", type=Path, default=Path("artifacts/lifted"))
    args = p.parse_args(argv)
    internal = args.class_name.replace(".", "/")
    classfile_bytes = read_entry(args.jar, internal + ".class")
    vmraw = (args.decrypted / f"{args.class_name}.vmraw").read_bytes()
    vf = vm_payload.parse(vmraw)
    sep = vm_constants.detect_separator(vf) or "It8dVA"
    result = lift_class(args.class_name, classfile_bytes, vmraw, sep)
    args.out.mkdir(parents=True, exist_ok=True)
    out_path = args.out / f"{internal.replace('/', '.')}.class"
    out_path.write_bytes(result.bytes)
    print(f"wrote {out_path}  ({len(result.bytes)} bytes)")
    print(f"  lifted methods: {len(result.lifted_methods)}")
    for name, key in result.lifted_methods:
        print(f"    + {name}  (vm key {key})")
    if result.stub_methods:
        print(f"  stubbed methods: {len(result.stub_methods)}")
        for name, key, opc in result.stub_methods:
            print(f"    ~ {name}  (vm key {key})  unmapped opcode {opc}")
    if result.skipped_methods:
        print(f"  skipped methods: {len(result.skipped_methods)}")
        for name, key, reason in result.skipped_methods:
            print(f"    - {name}  (vm key {key})  {reason}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
