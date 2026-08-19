#!/usr/bin/env python3
"""
Interactive Teach & Record Script for Column 3 exact drop pose and high approach pose.
Measures all 4 joint angles (j1, j2, j3, j4) exactly as you physically position the arm.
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

JOINT_IDS = [11, 12, 13, 14, 15]

def tick_to_rad(tick):
    return (tick - 2048) * math.pi / 2048.0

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

def record_pose(ph, pkt, label):
    torque(ph, pkt, False)
    print(f"\n🟢 TORQUE OFF — Move arm freely by hand.")
    input(f">>> Position arm at: {label}\n    Hold steady, then press ENTER to record... ")
    joints = read_joints(ph, pkt)
    j1, j2, j3, j4 = joints[:4]
    print(f"  ✓ Recorded {label}:")
    print(f"    Joints: j1={j1:.4f}, j2={j2:.4f}, j3={j3:.4f}, j4={j4:.4f}")
    return joints[:4]

def main():
    try:
        from dynamixel_sdk import PortHandler, PacketHandler
    except ImportError:
        print("ERROR: dynamixel_sdk not installed"); sys.exit(1)

    ph  = PortHandler(PORT)
    pkt = PacketHandler(2.0)

    if not ph.openPort() or not ph.setBaudRate(BAUD):
        print(f"ERROR: cannot open {PORT}"); sys.exit(1)

    print("=" * 65)
    print("RECORD EXACT DROP & HIGH APPROACH POSES FOR COLUMN 3")
    print("=" * 65)

    print("\n-------------------------------------------------------------")
    print("  STEP 1/2 — Column 3 Top Drop Position (Exact slot drop pose)")
    print("-------------------------------------------------------------")
    drop_j = record_pose(ph, pkt, "Column 3 slot drop (place gripper inside top slot, measure arm bend)")

    print("\n-------------------------------------------------------------")
    print("  STEP 2/2 — High Approach Pose (High above board before drop)")
    print("-------------------------------------------------------------")
    high_j = record_pose(ph, pkt, "High Approach (pull arm straight UP/BACK above board)")

    print("\n" + "=" * 65)
    print("MEASURED JOINT VALUES")
    print("=" * 65)
    print(f"DROP_JOINTS_COL3  = [{drop_j[0]:.4f}, {drop_j[1]:.4f}, {drop_j[2]:.4f}, {drop_j[3]:.4f}]")
    print(f"HIGH_JOINTS_COL3  = [{high_j[0]:.4f}, {high_j[1]:.4f}, {high_j[2]:.4f}, {high_j[3]:.4f}]")

    # Update driver script automatically
    driver_file = os.path.join(os.path.dirname(__file__), "open_manipulator_driver.py")
    if os.path.exists(driver_file):
        with open(driver_file, "r") as f:
            content = f.read()

        import re
        content = re.sub(
            r'DROP_JOINTS_COL3\s*=\s*\[[^\]]+\]',
            f'DROP_JOINTS_COL3 = [{drop_j[0]:.4f}, {drop_j[1]:.4f}, {drop_j[2]:.4f}, {drop_j[3]:.4f}]',
            content
        )
        content = re.sub(
            r'HIGH_JOINTS_COL3\s*=\s*\[[^\]]+\]',
            f'HIGH_JOINTS_COL3 = [{high_j[0]:.4f}, {high_j[1]:.4f}, {high_j[2]:.4f}, {high_j[3]:.4f}]',
            content
        )

        with open(driver_file, "w") as f:
            f.write(content)
        print(f"\n✓ Updated open_manipulator_driver.py automatically!")

    ph.closePort()
    print("Done.")

if __name__ == "__main__":
    main()
