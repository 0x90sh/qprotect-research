from __future__ import annotations
import struct
from typing import Iterator

_FIXED: dict[int, int] = {
    0: 0,
    1: 0,
    2: 0,
    3: 0,
    4: 0,
    5: 0,
    6: 0,
    7: 0,
    8: 0,
    9: 0,
    10: 0,
    11: 0,
    12: 0,
    13: 0,
    14: 0,
    15: 0,
    16: 1,
    17: 2,
    18: 1,
    19: 2,
    20: 2,
    21: 1,
    22: 1,
    23: 1,
    24: 1,
    25: 1,
    26: 0,
    27: 0,
    28: 0,
    29: 0,
    30: 0,
    31: 0,
    32: 0,
    33: 0,
    34: 0,
    35: 0,
    36: 0,
    37: 0,
    38: 0,
    39: 0,
    40: 0,
    41: 0,
    42: 0,
    43: 0,
    44: 0,
    45: 0,
    46: 0,
    47: 0,
    48: 0,
    49: 0,
    50: 0,
    51: 0,
    52: 0,
    53: 0,
    54: 1,
    55: 1,
    56: 1,
    57: 1,
    58: 1,
    59: 0,
    60: 0,
    61: 0,
    62: 0,
    63: 0,
    64: 0,
    65: 0,
    66: 0,
    67: 0,
    68: 0,
    69: 0,
    70: 0,
    71: 0,
    72: 0,
    73: 0,
    74: 0,
    75: 0,
    76: 0,
    77: 0,
    78: 0,
    79: 0,
    80: 0,
    81: 0,
    82: 0,
    83: 0,
    84: 0,
    85: 0,
    86: 0,
    87: 0,
    88: 0,
    89: 0,
    90: 0,
    91: 0,
    92: 0,
    93: 0,
    94: 0,
    95: 0,
    96: 0,
    97: 0,
    98: 0,
    99: 0,
    100: 0,
    101: 0,
    102: 0,
    103: 0,
    104: 0,
    105: 0,
    106: 0,
    107: 0,
    108: 0,
    109: 0,
    110: 0,
    111: 0,
    112: 0,
    113: 0,
    114: 0,
    115: 0,
    116: 0,
    117: 0,
    118: 0,
    119: 0,
    120: 0,
    121: 0,
    122: 0,
    123: 0,
    124: 0,
    125: 0,
    126: 0,
    127: 0,
    128: 0,
    129: 0,
    130: 0,
    131: 0,
    132: 2,
    133: 0,
    134: 0,
    135: 0,
    136: 0,
    137: 0,
    138: 0,
    139: 0,
    140: 0,
    141: 0,
    142: 0,
    143: 0,
    144: 0,
    145: 0,
    146: 0,
    147: 0,
    148: 0,
    149: 0,
    150: 0,
    151: 0,
    152: 0,
    153: 2,
    154: 2,
    155: 2,
    156: 2,
    157: 2,
    158: 2,
    159: 2,
    160: 2,
    161: 2,
    162: 2,
    163: 2,
    164: 2,
    165: 2,
    166: 2,
    167: 2,
    168: 2,
    169: 1,
    172: 0,
    173: 0,
    174: 0,
    175: 0,
    176: 0,
    177: 0,
    178: 2,
    179: 2,
    180: 2,
    181: 2,
    182: 2,
    183: 2,
    184: 2,
    185: 4,
    186: 4,
    187: 2,
    188: 1,
    189: 2,
    190: 0,
    191: 0,
    192: 2,
    193: 2,
    194: 0,
    195: 0,
    197: 3,
    198: 2,
    199: 2,
    200: 4,
    201: 4,
}
OPNAMES = {
    18: "ldc",
    19: "ldc_w",
    20: "ldc2_w",
    178: "getstatic",
    179: "putstatic",
    180: "getfield",
    181: "putfield",
    182: "invokevirtual",
    183: "invokespecial",
    184: "invokestatic",
    185: "invokeinterface",
    186: "invokedynamic",
    187: "new",
    189: "anewarray",
    192: "checkcast",
    193: "instanceof",
    167: "goto",
    200: "goto_w",
    172: "ireturn",
    173: "lreturn",
    174: "freturn",
    175: "dreturn",
    176: "areturn",
    177: "return",
}


def iter_instructions(code: bytes) -> Iterator[tuple[int, int, bytes]]:
    i = 0
    n = len(code)
    while i < n:
        op = code[i]
        start = i
        i += 1
        if op == 170:
            pad = (4 - i % 4) % 4
            i += pad
            i += 4
            low = struct.unpack_from(">i", code, i)[0]
            i += 4
            high = struct.unpack_from(">i", code, i)[0]
            i += 4
            i += 4 * (high - low + 1)
            yield (start, op, b"")
            continue
        if op == 171:
            pad = (4 - i % 4) % 4
            i += pad
            i += 4
            npairs = struct.unpack_from(">i", code, i)[0]
            i += 4
            i += 8 * npairs
            yield (start, op, b"")
            continue
        if op == 196:
            sub = code[i]
            i += 1
            if sub == 132:
                operand = code[start + 1 : i + 4]
                i += 4
            else:
                operand = code[start + 1 : i + 2]
                i += 2
            yield (start, op, operand)
            continue
        operand_len = _FIXED.get(op)
        if operand_len is None:
            yield (start, op, b"")
            continue
        ops = code[i : i + operand_len]
        i += operand_len
        yield (start, op, ops)
