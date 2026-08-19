#!/usr/bin/env python3
"""
Standalone test: move arm to column 0 drop position (no ROS needed).
Run directly: python3 test_col0_drop.py

Steps:
  1. Lifts arm to safe high position
  2. Moves to PRE-DROP above column 0  (world x=0.225, y=0.092, z=0.26)
  3. Moves to DROP position at column 0 (world x=0.226, y=0.092, z=0.23)
  4. Waits for user to inspect, then retracts and goes home.
"""

import math
import time
import sys

PORT   = "/dev/ttyACM0"
BAUD   = 1_000_000

# Dynamixel XL430 addresses
ADDR_TORQUE_ENABLE   = 64
ADDR_LED_ENABLE      = 65
ADDR_GOAL_VELOCITY   = 112
ADDR_GOAL_ACCEL      = 108
ADDR_GOAL_POSITION   = 116
ADDR_PRESENT_POSITION = 132

JOINT_IDS = [11, 12, 13, 14, 15]   # J1(base), J2(shoulder), J3(elbow), J4(wrist), gripper

# ── Robot geometry ────────────────────────────────────────────────────────────
L2, L3, L4  = 0.130, 0.124, 0.126
BASE_HEIGHT  = 0.077

# ── Kinematics ────────────────────────────────────────────────────────────────
def ik_for_xz(x, z, wrist_angle_rad=1.309):
    """2-D IK in sagittal plane.  x = radial reach, z = height."""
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

def rad_to_tick(rad):
    return max(0, min(4095, int(2048 + rad * 2048.0 / math.pi)))

def tick_to_rad(tick):
    return (tick - 2048) * math.pi / 2048.0

# ── Dynamixel helpers ─────────────────────────────────────────────────────────
def move_joints(ph, pkt, rads, timeout=5.0):
    ticks = [rad_to_tick(r) for r in rads[:4]]
    for i, tick in enumerate(ticks):
        pkt.write4ByteTxRx(ph, JOINT_IDS[i], ADDR_GOAL_POSITION, tick)
    t0 = time.time()
    while time.time() - t0 < timeout:
        done = all(
            abs(pkt.read4ByteTxRx(ph, JOINT_IDS[i], ADDR_PRESENT_POSITION)[0] - ticks[i]) <= 35
            for i in range(4)
        )
        if done:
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
            if open_ and abs(pos - 1800) < 40:
                break
            elif not open_:
                if pos >= 2200 or (abs(pos - prev) < 3 and prev != -1):
                    stuck += 1
                    if stuck >= 3 or pos >= 2230:
                        break
                else:
                    stuck = 0
            prev = pos
        time.sleep(0.08)
    time.sleep(0.5)

# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    try:
        from dynamixel_sdk import PortHandler, PacketHandler, COMM_SUCCESS
    except ImportError:
        print("ERROR: dynamixel_sdk not installed. Run: pip install dynamixel_sdk")
        sys.exit(1)

    ph  = PortHandler(PORT)
    pkt = PacketHandler(2.0)

    if not ph.openPort():
        print(f"ERROR: Cannot open port {PORT}")
        sys.exit(1)
    if not ph.setBaudRate(BAUD):
        print(f"ERROR: Cannot set baudrate {BAUD}")
        sys.exit(1)

    print(f"Connected on {PORT} @ {BAUD} baud")

    # Enable torque + LED + speed
    for d_id in JOINT_IDS:
        hw_err, res, _ = pkt.read1ByteTxRx(ph, d_id, 70)
        if res == 0 and hw_err != 0:
            print(f"  Servo {d_id} HW error {hw_err} — rebooting...")
            pkt.reboot(ph, d_id)
            time.sleep(1.0)
        pkt.write1ByteTxRx(ph, d_id, ADDR_TORQUE_ENABLE, 1)
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, 1)
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_VELOCITY, 30)   # slow for testing
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_ACCEL, 8)

    # ── Column 0 geometry ─────────────────────────────────────────────────────
    COLUMN = 0
    target_y = 0.092          # column 0 Y position
    X_PRE, X_DROP = 0.225, 0.226
    Z_PRE, Z_DROP = 0.26, 0.23

    r_pre  = math.sqrt(X_PRE**2  + target_y**2)
    r_drop = math.sqrt(X_DROP**2 + target_y**2)
    col_angle = math.atan2(target_y, X_DROP)

    ik_pre  = ik_for_xz(r_pre,  Z_PRE)
    ik_drop = ik_for_xz(r_drop, Z_DROP)

    if ik_pre is None or ik_drop is None:
        print("ERROR: IK solution unreachable for column 0!")
        ph.closePort()
        sys.exit(1)

    pre_j2,  pre_j3,  pre_j4  = ik_pre
    drop_j2, drop_j3, drop_j4 = ik_drop

    print(f"\nColumn {COLUMN}:")
    print(f"  target_y   = {target_y:.3f} m")
    print(f"  col_angle  = {math.degrees(col_angle):.2f}°  ({col_angle:.4f} rad)")
    print(f"  r_drop     = {r_drop:.4f} m")
    print(f"  Pre-drop   joints: j1={col_angle:.3f}, j2={pre_j2:.3f}, j3={pre_j3:.3f}, j4={pre_j4:.3f}")
    print(f"  Drop       joints: j1={col_angle:.3f}, j2={drop_j2:.3f}, j3={drop_j3:.3f}, j4={drop_j4:.3f}")

    # ── Motion sequence ───────────────────────────────────────────────────────
    print("\n[1/5] Opening gripper...")
    set_gripper(ph, pkt, open_=True)

    print("[2/5] Safe high lift (away from board)...")
    move_joints(ph, pkt, [col_angle, -0.65, 0.75, 1.2])

    print("[3/5] Moving to PRE-DROP position above column 0  (x=0.225, y=0.092, z=0.26)...")
    move_joints(ph, pkt, [col_angle, pre_j2, pre_j3, pre_j4])

    print("[4/5] Moving to DROP position at column 0         (x=0.226, y=0.092, z=0.23)...")
    move_joints(ph, pkt, [col_angle, drop_j2, drop_j3, drop_j4])

    input("\n>>> ARM IS AT DROP POSITION FOR COLUMN 0 — inspect now, then press ENTER to retract... ")

    print("[5/5] Retracting to pre-drop, then going home...")
    move_joints(ph, pkt, [col_angle, pre_j2, pre_j3, pre_j4])
    move_joints(ph, pkt, [0.0, -0.877, 0.265, 1.914])   # observation pose

    # Disable LED
    for d_id in JOINT_IDS:
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, 0)

    ph.closePort()
    print("Done.")


if __name__ == "__main__":
    main()
