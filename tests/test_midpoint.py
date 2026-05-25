from __future__ import annotations

from pathlib import Path

from qprotect_lifter.common import classfile, vm_constants, vm_payload
from qprotect_lifter.common.bytecode import iter_instructions
from qprotect_lifter.common.jar import read_entry
from qprotect_lifter.decrypt import decrypt_class, load_seed_map
from qprotect_lifter.lifter import lift_class

ROOT = Path(__file__).resolve().parents[1]
JAR = ROOT / "samples" / "obf-test-1.0-SNAPSHOT-obf.jar"
SEEDS = ROOT / "data" / "seeds.json"
MIDPOINT = "dev.sim0n.iridium.math.statistic.function.impl.Midpoint"


def opcodes(code: bytes) -> list[int]:
    return [op for _offset, op, _operands in iter_instructions(code)]


def test_midpoint_lifts_to_jvm_bytecode() -> None:
    seed = load_seed_map(SEEDS)[MIDPOINT]
    vmraw = decrypt_class(JAR, MIDPOINT, seed)
    parsed = vm_payload.parse(vmraw)
    separator = vm_constants.detect_separator(parsed) or "It8dVA"
    class_bytes = read_entry(JAR, MIDPOINT.replace(".", "/") + ".class")
    result = lift_class(MIDPOINT, class_bytes, vmraw, separator)
    assert result.stub_methods == []
    assert result.skipped_methods == []
    assert len(result.lifted_methods) == 2
    lifted = classfile.parse(result.bytes)
    init = next(method for method in lifted.methods if method.name == "<init>")
    evaluate = next(method for method in lifted.methods if method.name == "evaluate")
    assert opcodes(init.code()) == [0x2A, 0xB7, 0xB1]
    assert opcodes(evaluate.code()) == [
        0xBB,
        0x59,
        0xB7,
        0x2B,
        0xB6,
        0x49,
        0xBB,
        0x59,
        0xB7,
        0x2B,
        0xB6,
        0x39,
        0x28,
        0x18,
        0x63,
        0x14,
        0x6F,
        0xAF,
    ]
