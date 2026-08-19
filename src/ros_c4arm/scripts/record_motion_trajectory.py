#!/usr/bin/env python3
"""
Interactive Motion Recording Script for OpenManipulator-X:
  1. Disables torque on all arm joints + gripper (arm moves freely by hand).
  2. Asks user to position arm at starting position (e.g. Pickup / Observation).
  3. Continuous recording at 20 Hz while user manually guides the arm through the drop path.
  4. Saves recorded trajectory waypoints to file.
  5. Re-enables torque and replays the exact recorded motion path back to verify.
"""

import math
import time
import sys
import json
import os
import threading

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

def move_joints(ph, pkt, rads, timeout=4.0):
    ticks = [rad_to_tick(r) for r in rads[:4]]
    for i, d_id in enumerate(ARM_IDS):
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_POSITION, ticks[i])
    t0 = time.time()
    while time.time() - t0 < timeout:
        if all(abs(pkt.read4ByteTxRx(ph, ARM_IDS[i], ADDR_PRESENT_POSITION)[0] - ticks[i]) <= 35
               for i in range(4)):
            break
        time.sleep(0.05)

def main():
    try:
        from dynamixel_sdk import PortHandler, PacketHandler
    except ImportError:
        print("ERROR: dynamixel_sdk not installed"); sys.exit(1)

    ph  = PortHandler(PORT)
    pkt = PacketHandler(2.0)

    if not ph.openPort():   print(f"ERROR: cannot open {PORT}"); sys.exit(1)
    if not ph.setBaudRate(BAUD): print("ERROR: set baudrate"); sys.exit(1)

    print("=" * 60)
    print("MANUAL MOTION RECORDING FOR CONNECT 4 ARM")
    print("=" * 60)

    # Disable torque
    torque(ph, pkt, False)
    print("\n🟢 TORQUE OFF — Arm and gripper are completely loose.")
    print("Step 1: Manually move the arm to the STARTING position (Pickup / Observation).")
    input("\nHold steady at STARTING position, then press ENTER to start recording... ")

    recording = True
    recorded_points = []

    def record_loop():
        while recording:
            j = read_joints(ph, pkt)
            recorded_points.append(j[:4])  # save j1-j4
            time.sleep(0.05)  # 20 Hz sample rate

    rec_thread = threading.Thread(target=record_loop, daemon=True)
    rec_thread.start()

    print("\n🔴 RECORDING IN PROGRESS!")
    print("Move the arm BY HAND along your desired arch path to the DROP SLOT.")
    input("\nWhen the arm reaches the DROP SLOT, press ENTER to stop recording... ")

    recording = False
    rec_thread.join(timeout=1.0)

    print(f"\n✅ Recorded {len(recorded_points)} raw waypoints ({len(recorded_points)*0.05:.1f} seconds of motion).")

    # Filter waypoints: remove duplicate/tiny movement points
    filtered_points = []
    for pt in recorded_points:
        if not filtered_points:
            filtered_points.append(pt)
        else:
            diff = max(abs(pt[i] - filtered_points[-1][i]) for i in range(4))
            if diff >= 0.02:  # >0.02 rad change
                filtered_points.append(pt)

    if not filtered_points or filtered_points[-1] != recorded_points[-1]:
        filtered_points.append(recorded_points[-1])

    print(f"Filtered down to {len(filtered_points)} key trajectory waypoints:")
    print(f"  Start joints: {[round(v, 3) for v in filtered_points[0]]}")
    print(f"  End joints  : {[round(v, 3) for v in filtered_points[-1]]}")

    # Save to json file
    out_path = os.path.join(os.path.dirname(__file__), "../config/recorded_drop_trajectory.json")
    with open(out_path, "w") as f:
        json.dump({
            "raw_count": len(recorded_points),
            "filtered_count": len(filtered_points),
            "waypoints": filtered_points
        }, f, indent=2)
    print(f"\n✓ Saved trajectory to {os.path.abspath(out_path)}")

    input("\nPress ENTER to re-enable torque and REPLAY your recorded motion... ")

    torque(ph, pkt, True)
    for d_id in JOINT_IDS:
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_VELOCITY, 40)
        pkt.write4ByteTxRx(ph, d_id, ADDR_GOAL_ACCEL, 10)

    print("\nReplaying recorded trajectory...")
    for i, pt in enumerate(filtered_points):
        move_joints(ph, pkt, pt, timeout=2.0)
        time.sleep(0.05)

    print("\nReplay complete! Returning to observation pose...")
    move_joints(ph, pkt, [0.0, -0.877, 0.265, 1.914])

    for d_id in JOINT_IDS:
        pkt.write1ByteTxRx(ph, d_id, ADDR_LED_ENABLE, 0)
    ph.closePort()
    print("Done.")

if __name__ == "__main__":
    main()
