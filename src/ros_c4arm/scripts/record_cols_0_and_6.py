#!/usr/bin/env python3
"""
Interactive Teach & Record Script for Column 0 and Column 6 drop positions.
Disables torque (loose arm), records:
  1. Column 0 top drop slot (leftmost)
  2. Column 6 top drop slot (rightmost)
  3. Fixed coin pickup spot (dispenser)
  4. Home / rest position

Saves results to taught_positions.json and updates open_manipulator_driver.py!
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

JOINT_IDS = [11, 12, 13, 14, 15]   # All 5 servos (arm + gripper)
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

def torque(ph, pkt, enable):
    val = 1 if enable else 0
    for d_id in JOINT_IDS:
        pkt.write1ByteTxRx(ph, d_id, ADDR_TORQUE_ENABLE, val)
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, val)

def read_joints(ph, pkt):
    rads = []
    for d_id in JOINT_IDS:
        tick, res, _ = pkt.read4ByteTxRx(ph, d_id, ADDR_PRESENT_POSITION)
        rads.append(tick_to_rad(tick) if res == 0 else 0.0)
    return rads

def record_position(ph, pkt, label):
    torque(ph, pkt, False)
    print(f"\n🟢 TORQUE OFF — Move arm freely by hand.")
    input(f">>> Position arm at: {label}\n    Hold steady, then press ENTER to record... ")
    joints = read_joints(ph, pkt)
    j1, j2, j3, j4 = joints[:4]
    wx, wy, wz = fk_world(j1, j2, j3, j4)
    print(f"  ✓ Recorded {label}:")
    print(f"    Joints : j1={j1:.4f}, j2={j2:.4f}, j3={j3:.4f}, j4={j4:.4f}")
    print(f"    World  : x={wx:.4f} m, y={wy:.4f} m, z={wz:.4f} m")
    return {"label": label, "joints": joints, "world": [wx, wy, wz]}

def main():
    try:
        from dynamixel_sdk import PortHandler, PacketHandler
    except ImportError:
        print("ERROR: dynamixel_sdk not installed"); sys.exit(1)

    ph  = PortHandler(PORT)
    pkt = PacketHandler(2.0)

    if not ph.openPort():   print(f"ERROR: cannot open {PORT}"); sys.exit(1)
    if not ph.setBaudRate(BAUD): print("ERROR: set baudrate"); sys.exit(1)

    print("=" * 65)
    print("TEACH & RECORD: COLUMN 0 AND COLUMN 6 TOP DROP POSITIONS")
    print("=" * 65)

    results = {}

    print("\n-------------------------------------------------------------")
    print("  STEP 1/4 — Column 0 Top Drop Slot (Leftmost Slot)")
    print("-------------------------------------------------------------")
    results["col0"] = record_position(ph, pkt, "Column 0 top drop slot (leftmost)")

    print("\n-------------------------------------------------------------")
    print("  STEP 2/4 — Column 6 Top Drop Slot (Rightmost Slot)")
    print("-------------------------------------------------------------")
    results["col6"] = record_position(ph, pkt, "Column 6 top drop slot (rightmost)")

    print("\n-------------------------------------------------------------")
    print("  STEP 3/4 — Fixed Coin Pickup Position (Dispenser Spot)")
    print("-------------------------------------------------------------")
    results["pickup"] = record_position(ph, pkt, "Coin Pickup Spot (dispenser grab point)")

    print("\n-------------------------------------------------------------")
    print("  STEP 4/4 — Home / Rest Position (Folded Down)")
    print("-------------------------------------------------------------")
    results["home"] = record_position(ph, pkt, "Home / Rest Position")

    # Save to JSON
    config_path = os.path.join(os.path.dirname(__file__), "../config/taught_positions.json")
    with open(config_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\n✓ Saved all taught positions to {os.path.abspath(config_path)}")

    # Display recorded values to copy/paste or auto-apply
    col0_j   = results["col0"]["joints"][:4]
    col6_j   = results["col6"]["joints"][:4]
    pickup_j = results["pickup"]["joints"][:4]
    home_j   = results["home"]["joints"][:4]

    print("\n" + "=" * 65)
    print("RECORDED JOINT VALUES")
    print("=" * 65)
    print(f"DROP_JOINTS_COL0 = [{col0_j[0]:.4f}, {col0_j[1]:.4f}, {col0_j[2]:.4f}, {col0_j[3]:.4f}]")
    print(f"DROP_JOINTS_COL6 = [{col6_j[0]:.4f}, {col6_j[1]:.4f}, {col6_j[2]:.4f}, {col6_j[3]:.4f}]")
    print(f"PICKUP_JOINTS    = [{pickup_j[0]:.4f}, {pickup_j[1]:.4f}, {pickup_j[2]:.4f}, {pickup_j[3]:.4f}]")
    print(f"HOME_RADS        = [{home_j[0]:.4f}, {home_j[1]:.4f}, {home_j[2]:.4f}, {home_j[3]:.4f}]")

    # Automatically update open_manipulator_driver.py file
    driver_file = os.path.join(os.path.dirname(__file__), "open_manipulator_driver.py")
    if os.path.exists(driver_file):
        with open(driver_file, "r") as f:
            content = f.read()

        import re
        content = re.sub(r'DROP_JOINTS_COL0\s*=\s*\[[^\]]+\]', f'DROP_JOINTS_COL0 = [{col0_j[0]:.4f}, {col0_j[1]:.4f}, {col0_j[2]:.4f}, {col0_j[3]:.4f}]', content)
        content = re.sub(r'DROP_JOINTS_COL6\s*=\s*\[[^\]]+\]', f'DROP_JOINTS_COL6 = [{col6_j[0]:.4f}, {col6_j[1]:.4f}, {col6_j[2]:.4f}, {col6_j[3]:.4f}]', content)
        content = re.sub(r'PICKUP_JOINTS\s*=\s*\[[^\]]+\]', f'PICKUP_JOINTS    = [{pickup_j[0]:.4f}, {pickup_j[1]:.4f}, {pickup_j[2]:.4f}, {pickup_j[3]:.4f}]', content)

        with open(driver_file, "w") as f:
            f.write(content)
        print(f"\n✓ Updated open_manipulator_driver.py automatically!")

    ph.closePort()
    print("Done.")

if __name__ == "__main__":
    main()
