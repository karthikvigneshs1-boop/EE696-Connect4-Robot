#!/usr/bin/env python3
"""
Teach-by-hand script — records ALL key arm positions:
  1. Column 0 drop position  (leftmost board slot)
  2. Column 6 drop position  (rightmost board slot)
  3. Home / rest position
  4. Fixed coin pickup position (dispenser grab point)

Run: python3 teach_positions.py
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

JOINT_IDS = [11, 12, 13, 14, 15]   # all servos (arm + gripper)
ARM_IDS   = [11, 12, 13, 14]        # arm joints only (used for FK / motion)

L2, L3, L4  = 0.130, 0.124, 0.126
BASE_HEIGHT  = 0.077

# ── Kinematics ────────────────────────────────────────────────────────────────
def tick_to_rad(tick):
    return (tick - 2048) * math.pi / 2048.0

def rad_to_tick(rad):
    return max(0, min(4095, int(2048 + rad * 2048.0 / math.pi)))

def fk_world(j1, j2, j3, j4):
    """Forward kinematics → (x_world, y_world, z_world) of end-effector tip."""
    x2 = L2 * math.cos(j2)
    z2 = BASE_HEIGHT + L2 * math.sin(j2)
    x3 = x2 + L3 * math.cos(j2 + j3)
    z3 = z2 + L3 * math.sin(j2 + j3)
    total = j2 + j3 + j4
    r  = x3 + L4 * math.cos(total)
    z4 = z3 + L4 * math.sin(total)
    return r * math.cos(j1), r * math.sin(j1), z4

# ── Dynamixel helpers ─────────────────────────────────────────────────────────
def torque(ph, pkt, enable):
    val = 1 if enable else 0
    for d_id in JOINT_IDS:
        pkt.write1ByteTxRx(ph, d_id, ADDR_TORQUE_ENABLE, val)
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, val)

def read_joints(ph, pkt):
    """Read all 5 servos — [j1, j2, j3, j4, gripper]."""
    rads = []
    for d_id in JOINT_IDS:
        tick, res, _ = pkt.read4ByteTxRx(ph, d_id, ADDR_PRESENT_POSITION)
        rads.append(tick_to_rad(tick) if res == 0 else 0.0)
    return rads

def move_to(ph, pkt, rads, timeout=5.0):
    ticks = [rad_to_tick(r) for r in rads]
    for i, d_id in enumerate(ARM_IDS):
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_POSITION, ticks[i])
    t0 = time.time()
    while time.time() - t0 < timeout:
        if all(
            abs(pkt.read4ByteTxRx(ph, ARM_IDS[i], ADDR_PRESENT_POSITION)[0] - ticks[i]) <= 35
            for i in range(4)
        ):
            break
        time.sleep(0.08)
    time.sleep(0.35)

def record(ph, pkt, label):
    """Disable torque, wait for user, read joints, re-enable torque."""
    torque(ph, pkt, False)
    print(f"\n🟢  TORQUE OFF — move arm freely.")
    input(f"Position arm at: {label}\nHold steady, then press ENTER to record... ")
    joints = read_joints(ph, pkt)
    j1, j2, j3, j4 = joints[:4]
    wx, wy, wz = fk_world(j1, j2, j3, j4)
    print(f"  ✓  Recorded: {label}")
    print(f"     joints  : j1={j1:.4f}, j2={j2:.4f}, j3={j3:.4f}, j4={j4:.4f}, gripper={joints[4]:.4f}")
    print(f"     world   : x={wx:.4f} m,  y={wy:.4f} m,  z={wz:.4f} m")
    return {"label": label, "joints": joints, "world": [wx, wy, wz]}

# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    try:
        from dynamixel_sdk import PortHandler, PacketHandler
    except ImportError:
        print("ERROR: pip install dynamixel_sdk"); sys.exit(1)

    ph  = PortHandler(PORT)
    pkt = PacketHandler(2.0)

    if not ph.openPort():
        print(f"ERROR: cannot open {PORT}"); sys.exit(1)
    if not ph.setBaudRate(BAUD):
        print(f"ERROR: cannot set baudrate"); sys.exit(1)

    # Reboot any faulted servos
    for d_id in JOINT_IDS:
        hw_err, res, _ = pkt.read1ByteTxRx(ph, d_id, 70)
        if res == 0 and hw_err != 0:
            print(f"  Servo {d_id} HW error — rebooting...")
            pkt.reboot(ph, d_id); time.sleep(1.0)

    print(f"Connected on {PORT} @ {BAUD} baud")
    print("You will be asked to manually position the arm at 4 positions.")
    print("All joints AND gripper are free to move when torque is off.\n")

    results = {}

    # ── 1. Column 0 ───────────────────────────────────────────────────────────
    print("══════════════════════════════════════════════════════")
    print("  STEP 1/4 — Column 0 drop position (LEFTMOST slot)")
    print("══════════════════════════════════════════════════════")
    results["col0"] = record(ph, pkt, "Column 0 drop (leftmost slot, gripper above slot opening)")

    # ── 2. Column 6 ───────────────────────────────────────────────────────────
    print("\n══════════════════════════════════════════════════════")
    print("  STEP 2/4 — Column 6 drop position (RIGHTMOST slot)")
    print("══════════════════════════════════════════════════════")
    results["col6"] = record(ph, pkt, "Column 6 drop (rightmost slot, gripper above slot opening)")

    # ── 3. Home / rest position ───────────────────────────────────────────────
    print("\n══════════════════════════════════════════════════════")
    print("  STEP 3/4 — Home / rest position")
    print("══════════════════════════════════════════════════════")
    results["home"] = record(ph, pkt, "Home/rest position (arm folded down, out of the way)")

    # ── 4. Coin pickup position ───────────────────────────────────────────────
    print("\n══════════════════════════════════════════════════════")
    print("  STEP 4/4 — Fixed coin pickup position (dispenser grab point)")
    print("══════════════════════════════════════════════════════")
    results["pickup"] = record(ph, pkt, "Coin pickup (gripper closed around coin from dispenser)")

    # ── Summary ───────────────────────────────────────────────────────────────
    y0      = results["col0"]["world"][1]
    y6      = results["col6"]["world"][1]
    x_drop  = (results["col0"]["world"][0] + results["col6"]["world"][0]) / 2
    z_drop  = (results["col0"]["world"][2] + results["col6"]["world"][2]) / 2
    spacing = (y0 - y6) / 6

    print("\n\n══════════════════════════════════════════════════════")
    print("  SUMMARY — paste these into open_manipulator_driver.py")
    print("══════════════════════════════════════════════════════")

    print(f"\nCOLUMN_Y = [")
    for col in range(7):
        y = y0 - col * spacing
        print(f"    {y:+.4f},  # column {col}")
    print("]")

    print(f"\nX_DROP  = {x_drop:.4f}   # world forward distance at drop")
    print(f"Z_DROP  = {z_drop:.4f}   # world height at drop")
    print(f"Z_PRE   = {z_drop + 0.05:.4f}   # Z_DROP + 5 cm approach height")

    j = results["home"]["joints"]
    print(f"\nhome_rads   = [{j[0]:.4f}, {j[1]:.4f}, {j[2]:.4f}, {j[3]:.4f}]")

    j = results["pickup"]["joints"]
    print(f"pickup_joints = [{j[0]:.4f}, {j[1]:.4f}, {j[2]:.4f}, {j[3]:.4f}]")

    # Save JSON
    out_path = os.path.join(os.path.dirname(__file__), "../config/taught_positions.json")
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\n✓  Saved to {os.path.abspath(out_path)}")

    # ── Return to observation pose ────────────────────────────────────────────
    input("\nPress ENTER to re-enable torque and go to observation pose... ")
    torque(ph, pkt, True)
    for d_id in JOINT_IDS:
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_VELOCITY, 30)
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_ACCEL, 8)
    print("Moving to observation pose...")
    move_to(ph, pkt, [0.0, -0.877, 0.265, 1.914])

    torque(ph, pkt, False)  # leave loose at end
    ph.closePort()
    print("Done.")


if __name__ == "__main__":
    main()
