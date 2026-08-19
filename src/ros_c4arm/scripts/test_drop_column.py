#!/usr/bin/env python3
"""
Quick standalone test: runs the full drop sequence for any column.
No ROS needed — talks directly to Dynamixel servos.

Usage:
    python3 test_drop_column.py        # defaults to column 3 (centre)
    python3 test_drop_column.py 0      # test column 0 (leftmost)
    python3 test_drop_column.py 6      # test column 6 (rightmost)
    python3 test_drop_column.py 0 3 6  # test multiple columns in sequence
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

# ── Taught positions ──────────────────────────────────────────────────────────
COLUMN_Y = [
    +0.1282,  # column 0 (leftmost)
    +0.0851,  # column 1
    +0.0420,  # column 2
    -0.0011,  # column 3 (centre)
    -0.0442,  # column 4
    -0.0873,  # column 5
    -0.1305,  # column 6 (rightmost)
]

X_DROP = 0.3554
Z_DROP = 0.0621
Z_PRE  = 0.1121   # 5 cm above drop

HOME_RADS    = [0.0215, -1.6644, 1.5355, 0.1089]
PICKUP_JOINTS = [1.0094, 0.8237, 0.0706, 0.7164]
OBS_RADS     = [0.0, -0.877, 0.265, 1.914]

# ── Robot geometry ────────────────────────────────────────────────────────────
L2, L3, L4 = 0.130, 0.124, 0.126
BASE_HEIGHT = 0.077

def ik_for_xz(x, z, wrist_angle_rad=1.309):
    z_rel = z - BASE_HEIGHT
    wx = x - L4 * math.cos(wrist_angle_rad)
    wz = z_rel - L4 * math.sin(wrist_angle_rad)
    d  = math.sqrt(wx*wx + wz*wz)
    if d > (L2 + L3) or d < abs(L2 - L3):
        return None
    cos_j3 = max(-1.0, min(1.0, (d*d - L2*L2 - L3*L3) / (2.0*L2*L3)))
    j3     = math.acos(cos_j3)
    alpha  = math.atan2(wz, wx)
    beta   = math.acos(max(-1.0, min(1.0, (L2*L2 + d*d - L3*L3) / (2.0*L2*d))))
    j2     = alpha - beta
    j4     = wrist_angle_rad - j2 - j3
    return j2, j3, j4

# ── Dynamixel helpers ─────────────────────────────────────────────────────────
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

def set_gripper(ph, pkt, open_=True, timeout=3.0):
    target = 1800 if open_ else 2250
    pkt.write4ByteTxRx(ph, 15, ADDR_GOAL_POSITION, target)
    t0, prev, stuck = time.time(), -1, 0
    while time.time() - t0 < timeout:
        pos, res, _ = pkt.read4ByteTxRx(ph, 15, ADDR_PRESENT_POSITION)
        if res == 0:
            if open_ and abs(pos - 1800) < 40: break
            elif not open_:
                if pos >= 2200 or (abs(pos - prev) < 3 and prev != -1):
                    stuck += 1
                    if stuck >= 3 or pos >= 2230: break
                else: stuck = 0
            prev = pos
        time.sleep(0.08)
    time.sleep(0.5)

def drop_column(ph, pkt, column):
    target_y  = COLUMN_Y[column]
    r_pre     = math.sqrt(X_DROP**2 + target_y**2)
    r_drop    = math.sqrt(X_DROP**2 + target_y**2)
    col_angle = math.atan2(target_y, X_DROP)

    ik_pre  = ik_for_xz(r_pre,  Z_PRE)
    ik_drop = ik_for_xz(r_drop, Z_DROP)

    if ik_pre is None or ik_drop is None:
        print(f"  ✗ IK unreachable for column {column}!"); return False

    pre_j2,  pre_j3,  pre_j4  = ik_pre
    drop_j2, drop_j3, drop_j4 = ik_drop

    print(f"\n  Column {column}  (y={target_y:+.4f} m, angle={math.degrees(col_angle):.1f}°)")
    print(f"  Pre-drop  joints: [{col_angle:.4f}, {pre_j2:.4f}, {pre_j3:.4f}, {pre_j4:.4f}]")
    print(f"  Drop      joints: [{col_angle:.4f}, {drop_j2:.4f}, {drop_j3:.4f}, {drop_j4:.4f}]")

    print("  [1] Safe high lift...")
    move_joints(ph, pkt, [col_angle, -0.65, 0.75, 1.2])

    print("  [2] Pre-drop (5 cm above slot)...")
    move_joints(ph, pkt, [col_angle, pre_j2, pre_j3, pre_j4])

    print("  [3] Drop position (at slot opening)...")
    move_joints(ph, pkt, [col_angle, drop_j2, drop_j3, drop_j4])

    input(f"\n  >>> Arm at drop for column {column} — inspect, then ENTER to open gripper & retract... ")

    print("  [4] Opening gripper...")
    set_gripper(ph, pkt, open_=True)

    print("  [5] Retracting to pre-drop...")
    move_joints(ph, pkt, [col_angle, pre_j2, pre_j3, pre_j4])
    return True

# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    columns = [int(c) for c in sys.argv[1:]] if len(sys.argv) > 1 else [3]
    for c in columns:
        if not 0 <= c <= 6:
            print(f"Column {c} out of range (0-6)"); sys.exit(1)

    try:
        from dynamixel_sdk import PortHandler, PacketHandler
    except ImportError:
        print("ERROR: pip install dynamixel_sdk"); sys.exit(1)

    ph  = PortHandler(PORT)
    pkt = PacketHandler(2.0)
    if not ph.openPort():   print(f"ERROR: cannot open {PORT}"); sys.exit(1)
    if not ph.setBaudRate(BAUD): print("ERROR: baudrate"); sys.exit(1)

    for d_id in JOINT_IDS:
        hw_err, res, _ = pkt.read1ByteTxRx(ph, d_id, 70)
        if res == 0 and hw_err != 0:
            print(f"  Servo {d_id} HW error — rebooting..."); pkt.reboot(ph, d_id); time.sleep(1.0)
        pkt.write1ByteTxRx(ph, d_id, ADDR_TORQUE_ENABLE, 1)
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, 1)
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_VELOCITY, 30)
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_ACCEL, 8)

    print(f"Connected. Testing column(s): {columns}")

    print("\nOpening gripper & moving to observation pose...")
    set_gripper(ph, pkt, open_=True)
    move_joints(ph, pkt, OBS_RADS)

    for col in columns:
        drop_column(ph, pkt, col)

    print("\nReturning to observation pose...")
    move_joints(ph, pkt, OBS_RADS)

    for d_id in JOINT_IDS:
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, 0)

    ph.closePort()
    print("Done.")

if __name__ == "__main__":
    main()
