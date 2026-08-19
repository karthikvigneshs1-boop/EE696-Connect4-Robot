#!/usr/bin/env python3
"""
Quick utility script to disable torque on all 5 Dynamixel servos (arm + gripper).
Run: python3 loosen_arm.py
"""

import sys
from dynamixel_sdk import PortHandler, PacketHandler

PORT = "/dev/ttyACM0"
BAUD = 1_000_000

ADDR_TORQUE_ENABLE = 64
ADDR_LED_ENABLE    = 65
JOINT_IDS = [11, 12, 13, 14, 15]

def main():
    ph  = PortHandler(PORT)
    pkt = PacketHandler(2.0)

    if not ph.openPort() or not ph.setBaudRate(BAUD):
        print(f"ERROR: Cannot open {PORT} @ {BAUD}"); sys.exit(1)

    print("Disabling torque on all 5 servos...")
    for d_id in JOINT_IDS:
        pkt.write1ByteTxRx(ph, d_id, ADDR_TORQUE_ENABLE, 0)
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, 0)

    ph.closePort()
    print("🟢 ARM IS LOOSE — All joints and gripper are free to move.")

if __name__ == "__main__":
    main()
