#!/usr/bin/env python3
"""
Test script for Column 3 drop motion with Arch Back Trajectory:
  1. Observation pose (gripper open)
  2. Pickup coin pose (gripper closes)
  3. Observation pose (gripper STAYS CLOSED holding coin)
  4a. Arch Back pose (arm pulls UP and BACK away from board: j2=-0.65, j3=0.75, j4=1.2)
  4b. High Over Board pose (arm extends forward HIGH above board slot: +0.40 rad j2)
  4c. Descend into Column 3 top slot (raised height: j2 = -0.3310)
  5. Gripper opens (coin drops)
  6a. Retract straight up to High Over Board pose
  6b. Retract to Arch Back pose
  7. Return to Observation pose
"""

import math
import time
import sys

PORT = "/dev/ttyACM0"
BAUD = 1_000_000

ADDR_TORQUE_ENABLE    = 64
ADDR_LED_ENABLE       = 65
ADDR_GOAL_VELOCITY    = 112
ADDR_GOAL_ACCEL       = 108
ADDR_GOAL_POSITION    = 116
ADDR_PRESENT_POSITION = 132

JOINT_IDS = [11, 12, 13, 14, 15]

# Taught positions with raised height & high approach
DROP_JOINTS_COL3        = [0.0184, -0.3310, 0.3559, 0.1411]   # Raised height (+3.7 cm)
HIGH_APPROACH_J2_OFFSET = 0.40                                # High approach offset
PICKUP_JOINTS           = [1.0354, 0.8836, 0.0920, 0.6949]    # Pickup dispenser spot
OBS_RADS                = [0.0, -0.877, 0.265, 1.914]         # Observation pose

def rad_to_tick(rad):
    return max(0, min(4095, int(2048 + rad * 2048.0 / math.pi)))

def move_joints(ph, pkt, rads, timeout=5.0):
    ticks = [rad_to_tick(r) for r in rads[:4]]
    for i in range(4):
        pkt.write4ByteTxRx(ph, JOINT_IDS[i], ADDR_GOAL_POSITION, ticks[i])
    t0 = time.time()
    while time.time() - t0 < timeout:
        if all(abs(pkt.read4ByteTxRx(ph, JOINT_IDS[i], ADDR_PRESENT_POSITION)[0] - ticks[i]) <= 35
               for i in range(4)):
            break
        time.sleep(0.08)
    time.sleep(0.35)

def set_gripper(ph, pkt, open_=True):
    target = 1800 if open_ else 2250
    pkt.write4ByteTxRx(ph, 15, ADDR_GOAL_POSITION, target)
    time.sleep(1.0)

def main():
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
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_VELOCITY, 35)
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_ACCEL, 8)

    col_angle = DROP_JOINTS_COL3[0]
    arch_back_j = [col_angle, -0.65, 0.75, 1.2]

    high_above_slot_j = list(DROP_JOINTS_COL3)
    high_above_slot_j[1] += HIGH_APPROACH_J2_OFFSET

    print("=" * 60)
    print("TESTING ARCH BACK TRAJECTORY FOR COLUMN 3 DROP")
    print(f"  1. Arch Back           : {[round(v, 3) for v in arch_back_j]}")
    print(f"  2. High Over Board     : {[round(v, 3) for v in high_above_slot_j]}")
    print(f"  3. Descend to Slot Top : {[round(v, 3) for v in DROP_JOINTS_COL3]}")
    print("=" * 60)

    print("\n[Step 1] Moving to Observation Pose (Gripper Open)...")
    set_gripper(ph, pkt, open_=True)
    move_joints(ph, pkt, OBS_RADS)

    print("\n[Step 2] Moving to Pickup Position...")
    move_joints(ph, pkt, PICKUP_JOINTS)

    print("\n[Step 3] Closing Gripper (Grab Coin)...")
    set_gripper(ph, pkt, open_=False)

    print("\n[Step 4] Returning to Observation Pose (Holding Coin)...")
    move_joints(ph, pkt, OBS_RADS)

    input("\n>>> Press ENTER to execute STEP 4a: ARCH BACK (pull arm up & back)... ")

    print("\n[Step 4a] Arching arm back & high away from board...")
    move_joints(ph, pkt, arch_back_j)

    input("\n>>> Press ENTER to execute STEP 4b: HIGH OVER BOARD TOP... ")

    print("\n[Step 4b] Moving high over board top...")
    move_joints(ph, pkt, high_above_slot_j)

    input("\n>>> Press ENTER to execute STEP 4c: DESCEND INTO SLOT TOP... ")

    print("\n[Step 4c] Descending into Column 3 slot top...")
    move_joints(ph, pkt, DROP_JOINTS_COL3)

    input("\n>>> Arm at Column 3 drop position — inspect, then press ENTER to open gripper & retract... ")

    print("\n[Step 5] Opening Gripper (Dropping Coin)...")
    set_gripper(ph, pkt, open_=True)

    print("\n[Step 6a] Retracting straight up high over slot...")
    move_joints(ph, pkt, high_above_slot_j)

    print("\n[Step 6b] Retracting to Arch Back pose...")
    move_joints(ph, pkt, arch_back_j)

    print("\n[Step 7] Returning to Observation Pose...")
    move_joints(ph, pkt, OBS_RADS)

    for d_id in JOINT_IDS:
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, 0)

    ph.closePort()
    print("\n✅ Arch Back Trajectory Test completed cleanly.")

if __name__ == "__main__":
    main()
