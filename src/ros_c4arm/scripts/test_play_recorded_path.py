#!/usr/bin/env python3
"""
Test script that replays the EXACT recorded manual trajectory waypoints
from recorded_drop_trajectory.json (Pickup -> Arch -> Column 3 Drop Slot).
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
ADDR_GOAL_VELOCITY    = 112
ADDR_GOAL_ACCEL       = 108
ADDR_GOAL_POSITION    = 116
ADDR_PRESENT_POSITION = 132

JOINT_IDS = [11, 12, 13, 14, 15]
ARM_IDS   = [11, 12, 13, 14]

def tick_to_rad(tick):
    return (tick - 2048) * math.pi / 2048.0

def rad_to_tick(rad):
    return max(0, min(4095, int(2048 + rad * 2048.0 / math.pi)))

def move_joints(ph, pkt, rads, timeout=1.0):
    ticks = [rad_to_tick(r) for r in rads[:4]]
    for i, d_id in enumerate(ARM_IDS):
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_POSITION, ticks[i])
    t0 = time.time()
    while time.time() - t0 < timeout:
        if all(abs(pkt.read4ByteTxRx(ph, ARM_IDS[i], ADDR_PRESENT_POSITION)[0] - ticks[i]) <= 35
               for i in range(4)):
            break
        time.sleep(0.04)

def set_gripper(ph, pkt, open_=True):
    target = 1800 if open_ else 2250
    pkt.write4ByteTxRx(ph, 15, ADDR_GOAL_POSITION, target)
    time.sleep(1.0)

def main():
    json_path = os.path.join(os.path.dirname(__file__), "../config/recorded_drop_trajectory.json")
    if not os.path.exists(json_path):
        print(f"ERROR: {json_path} not found"); sys.exit(1)

    with open(json_path) as f:
        data = json.load(f)

    waypoints = data["waypoints"]
    print(f"Loaded {len(waypoints)} recorded waypoints.")

    # Split trajectory:
    # Waypoints 0..80: Home to Pickup
    # Waypoints 80..end: Pickup to Column 3 Drop Slot
    pickup_idx = 80
    for i, wp in enumerate(waypoints):
        if wp[0] > 0.5:  # Base turned right to pickup dispenser area (j1 > 0.5 rad)
            pickup_idx = i
            break

    pickup_wp = waypoints[pickup_idx]
    drop_wps  = waypoints[pickup_idx:]

    print(f"Pickup point at index {pickup_idx}: {[round(v, 3) for v in pickup_wp]}")
    print(f"Drop trajectory has {len(drop_wps)} waypoints (from pickup -> drop slot).")

    try:
        from dynamixel_sdk import PortHandler, PacketHandler
    except ImportError:
        print("ERROR: dynamixel_sdk not installed"); sys.exit(1)

    ph  = PortHandler(PORT)
    pkt = PacketHandler(2.0)

    if not ph.openPort():   print(f"ERROR: cannot open {PORT}"); sys.exit(1)
    if not ph.setBaudRate(BAUD): print("ERROR: set baudrate"); sys.exit(1)

    for d_id in JOINT_IDS:
        pkt.write1ByteTxRx(ph, d_id, ADDR_TORQUE_ENABLE, 1)
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, 1)
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_VELOCITY, 45)
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_ACCEL, 12)

    print("\n[1] Moving to Coin Pickup position...")
    set_gripper(ph, pkt, open_=True)
    move_joints(ph, pkt, pickup_wp, timeout=4.0)

    print("[2] Closing Gripper (Grab Coin)...")
    set_gripper(ph, pkt, open_=False)

    input("\n>>> Press ENTER to REPLAY YOUR EXACT MANUAL RECORDED TRAJECTORY to Column 3 drop slot... ")

    print("\n[3] Replaying exact hand-guided trajectory waypoints...")
    for i, wp in enumerate(drop_wps):
        move_joints(ph, pkt, wp, timeout=0.15)

    input("\n>>> Arm reached Column 3 drop position! Press ENTER to open gripper & retract... ")

    print("[4] Opening Gripper (Dropping Coin)...")
    set_gripper(ph, pkt, open_=True)

    print("[5] Retracting back along recorded trajectory in reverse...")
    for wp in reversed(drop_wps):
        move_joints(ph, pkt, wp, timeout=0.15)

    for d_id in JOINT_IDS:
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, 0)
    ph.closePort()
    print("\nDone.")

if __name__ == "__main__":
    main()
