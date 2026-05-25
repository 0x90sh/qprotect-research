from __future__ import annotations

MUL = 25214903917
INC = 11
MASK = (1 << 48) - 1


def keystream(seed: int, n: int) -> bytes:
    state = (seed ^ MUL) & MASK
    out = bytearray(n)
    for i in range(n):
        state = state * MUL + INC & MASK
        out[i] = state >> 40 & 255
    return bytes(out)


def decrypt(payload: bytes, seed: int) -> bytes:
    ks = keystream(seed, len(payload))
    return bytes((a ^ b for a, b in zip(payload, ks)))
