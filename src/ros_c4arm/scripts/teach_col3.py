#!/usr/bin/env python3
"""
Loosens the arm (torque off) so the user can manually position it at Column 3 (middle column top slot),
then records joint angles and world position upon pressing ENTER.
"""

import math
import time
import sys
import json
import os

PORT = "/dev/ttyACM0"
BAUD = 1_000_000

ADDR_TORQUE_ENABLE    = 64
ADDR_LED_ENABLE       = 65
ADDR_PRESENT_POSITION = 132

JOINT_IDS = [11, 12, 13, 14, 15]   # All servos (arm + gripper)
ARM_IDS   = [11, 12, 13, 14]

L2, L3, L4  = 0.130, 0.124, 0.126
BASE_HEIGHT  = 0.077

def tick_to_rad(tick):
    return (tick - 2048) * math.pi / 2048.0

def fk_world(j1, j2, j3, j4):
    x2 = L2 * math.cos(j2)
    z2 = BASE_HEIGHT + L2 * math.sin(j2)
    x3 = x2 + L3 * math.cos(j2 + j3)
    z3 = z2 + L3 * math.sin(j2 + j3)
    total = j2 + j3 + j4
    r  = x3 + L4 * math.cos(total)
    z4 = z3 + L4 * math.sin(total)
    return r * math.cos(j1), r * math.sin(j1), z4

def main():
    try:
        from dynamixel_sdk import PortHandler, PacketHandler
    except ImportError:
        print("ERROR: dynamixel_sdk not installed"); sys.exit(1)

    ph  = PortHandler(PORT)
    pkt = PacketHandler(2.0)

    if not ph.openPort():
        print(f"ERROR: cannot open {PORT}"); sys.exit(1)
    if not ph.setBaudRate(BAUD):
        print(f"ERROR: cannot set baudrate"); sys.exit(1)

    # Disable torque on all servos so arm moves freely
    for d_id in JOINT_IDS:
        pkt.write1ByteTxRx(ph, d_id, ADDR_TORQUE_ENABLE, 0)
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, 0)

    print("=" * 60)
    print("🟢 ARM IS LOOSE — Torque disabled on all joints + gripper.")
    print("Move the arm manually to the TOP DROP SLOT of Column 3 (middle column).")
    print("=" * 60)

    input("\nHold steady at Column 3 top slot, then press ENTER to record... ")

    # Read current joint positions
    rads = []
    for d_id in JOINT_IDS:
        tick, res, _ = pkt.read4ByteTxRx(ph, d_id, ADDR_PRESENT_POSITION)
        rads.append(tick_to_rad(tick) if res == 0 else 0.0)

    j1, j2, j3, j4 = rads[:4]
    gripper = rads[4]
    wx, wy, wz = fk_world(j1, j2, j3, j4)

    print("\n" + "=" * 60)
    print("✅ RECORDED COLUMN 3 (Middle Column Top Drop Slot)")
    print("=" * 60)
    print(f"  Joints (j1-j4) : [{j1:.4f}, {j2:.4f}, {j3:.4f}, {j4:.4f}]")
    print(f"  Gripper joint  : {gripper:.4f}")
    print(f"  World Coord    : x={wx:.4f} m, y={wy:.4f} m, z={wz:.4f} m")
    print("=" * 60)

    # Load existing taught_positions.json and update col3
    config_path = os.path.join(os.path.dirname(__file__), "../config/taught_positions.json")
    try:
        with open(config_path, "r") as f:
            data = json.load(f)
    except Exception:
        data = {}

    data["col3"] = {
        "label": "Column 3 drop (middle slot, gripper above slot opening)",
        "joints": rads,
        "world": [wx, wy, wz]
    }

    with open(config_path, "w") as f:
        json.dump(data, f, indent=2)

    print(f"\n✓ Saved Column 3 to {os.path.abspath(config_path)}")
    print("Keeping torque OFF. Port closed.")
    ph.closePort()

if __name__ == "__main__":
    main()
