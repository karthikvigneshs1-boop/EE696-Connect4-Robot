#!/usr/bin/env python3
"""
Demo: shows the full arm drop sequence for a given column using
the SAME constants as open_manipulator_driver.py.
Pauses at each waypoint so you can inspect the position.

Usage:
    python3 demo_drop_motion.py       # column 3 (centre)
    python3 demo_drop_motion.py 0     # column 0 (leftmost)
    python3 demo_drop_motion.py 6     # column 6 (rightmost)
"""

import math, time, sys

PORT = "/dev/ttyACM0"
BAUD = 1_000_000

ADDR_TORQUE_ENABLE    = 64
ADDR_LED_ENABLE       = 65
ADDR_GOAL_VELOCITY    = 112
ADDR_GOAL_ACCEL       = 108
ADDR_GOAL_POSITION    = 116
ADDR_PRESENT_POSITION = 132

JOINT_IDS = [11, 12, 13, 14, 15]

# ── Same constants as open_manipulator_driver.py ───────────────────────────────
DROP_JOINTS_COL0   = [0.2086,  0.2056, -0.6980, 0.7624]  # column 0 (leftmost)
DROP_JOINTS_COL6   = [-0.5077, 0.5308, -1.1796, 0.8989]  # column 6 (rightmost)
OBS_RADS           = [0.0, -0.877, 0.265, 1.914]

# ── Helpers ───────────────────────────────────────────────────────────────────
def rad_to_tick(rad):
    return max(0, min(4095, int(2048 + rad * 2048.0 / math.pi)))

def move_joints(ph, pkt, rads, timeout=5.0, label=""):
    ticks = [rad_to_tick(r) for r in rads[:4]]
    for i in range(4):
        pkt.write4ByteTxRx(ph, JOINT_IDS[i], ADDR_GOAL_POSITION, ticks[i])
    t0 = time.time()
    while time.time() - t0 < timeout:
        if all(abs(pkt.read4ByteTxRx(ph, JOINT_IDS[i], ADDR_PRESENT_POSITION)[0] - ticks[i]) <= 35
               for i in range(4)):
            break
        time.sleep(0.08)
    time.sleep(0.3)
    if label:
        input(f"  ✓  [{label}]  joints={[round(r,3) for r in rads[:4]]}  — inspect, then ENTER to continue...")

def set_gripper(ph, pkt, open_=True):
    target = 1800 if open_ else 2250
    pkt.write4ByteTxRx(ph, 15, ADDR_GOAL_POSITION, target)
    time.sleep(1.0)

# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    column = int(sys.argv[1]) if len(sys.argv) > 1 else 3

    try:
        from dynamixel_sdk import PortHandler, PacketHandler
    except ImportError:
        print("pip install dynamixel_sdk"); sys.exit(1)

    ph  = PortHandler(PORT)
    pkt = PacketHandler(2.0)
    if not ph.openPort():   print(f"Cannot open {PORT}"); sys.exit(1)
    if not ph.setBaudRate(BAUD): print("Baudrate fail"); sys.exit(1)

    for d_id in JOINT_IDS:
        pkt.write1ByteTxRx(ph, d_id, ADDR_TORQUE_ENABLE, 1)
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, 1)
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_VELOCITY, 25)
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_ACCEL, 6)

    # Compute waypoints
    t = column / 6.0
    base_j = [DROP_JOINTS_COL0[i] + t * (DROP_JOINTS_COL6[i] - DROP_JOINTS_COL0[i]) for i in range(4)]
    drop_j   = list(base_j);   drop_j[1]   = base_j[1]   + DROP_J2_RAISE
    unfold_j = list(drop_j);   unfold_j[1] = drop_j[1]   + UNFOLD_J2_OFFSET
    pre_j    = list(drop_j);   pre_j[1]    = drop_j[1]   + PRE_DROP_J2_OFFSET

    print(f"\nColumn {column}  (t={t:.3f})")
    print(f"  drop_j   = {[round(v,3) for v in drop_j]}")
    print(f"  unfold_j = {[round(v,3) for v in unfold_j]}  (j2 offset +{UNFOLD_J2_OFFSET})")
    print(f"  pre_j    = {[round(v,3) for v in pre_j]}")
    print()

    print("Starting demo — arm will pause at each waypoint.\n")
    set_gripper(ph, pkt, open_=True)

    move_joints(ph, pkt, OBS_RADS,                        label="OBSERVATION POSE (start)")
    move_joints(ph, pkt, [drop_j[0], -0.65, 0.75, 1.2],  label="SAFE LIFT (arm retracted high)")
    move_joints(ph, pkt, unfold_j,                         label=f"UNFOLD (j2 offset +{UNFOLD_J2_OFFSET}) — should clear board")
    move_joints(ph, pkt, pre_j,                            label="PRE-DROP (just above slot)")
    move_joints(ph, pkt, drop_j,                           label="DROP POSITION (release here)")

    print("\n  Opening gripper...")
    set_gripper(ph, pkt, open_=True)

    move_joints(ph, pkt, unfold_j,  label="RETRACT (back to unfold height)")
    move_joints(ph, pkt, OBS_RADS,  label="OBSERVATION POSE (done)")

    for d_id in JOINT_IDS:
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, 0)
    ph.closePort()
    print("\nDemo complete.")

if __name__ == "__main__":
    main()
