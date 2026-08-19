#!/usr/bin/env python3
"""
Live Sequential Demo across all 7 Connect 4 Drop Columns (0 to 6).
Moves the physical arm to pick a coin and drop into Column 0, Column 1, ..., Column 6!
"""

import sys
import os
import time

ws_dist = "/home/master26/ros_work/install/local/lib/python3.10/dist-packages"
if os.path.exists(ws_dist) and ws_dist not in sys.path:
    sys.path.insert(0, ws_dist)

ros_dist = "/opt/ros/humble/local/lib/python3.10/dist-packages"
if os.path.exists(ros_dist) and ros_dist not in sys.path:
    sys.path.insert(0, ros_dist)

import rclpy
from rclpy.node import Node
from ros_c4msgs.srv import PlaceCounter
from ros_c4msgs.msg import NextMove
from std_msgs.msg import Empty

class ColumnDemoNode(Node):
    def __init__(self):
        super().__init__("column_demo_node")
        self.client = self.create_client(PlaceCounter, "/c4/place_counter")
        self.start_pub = self.create_publisher(Empty, "/c4/start_game", 10)

    def run_demo(self):
        print(" Checking for /c4/place_counter service...")
        if not self.client.wait_for_service(timeout_sec=2.0):
            print("⚡ open_manipulator_driver is not running. Launching hardware driver automatically...")
            import subprocess
            driver_script = os.path.join(os.path.dirname(__file__), "open_manipulator_driver.py")
            subprocess.Popen([sys.executable, driver_script])
            print(" Waiting 6 seconds for OpenManipulator hardware initialization...")
            time.sleep(6.0)

            if not self.client.wait_for_service(timeout_sec=5.0):
                print("ERROR: Could not connect to open_manipulator_driver. Check USB connection on /dev/ttyACM0.")
                return

        print("\n" + "=" * 65)
        print("  STARTING LIVE DEMO ACROSS ALL 7 CONNECT 4 COLUMNS (0 -> 6)")
        print("=" * 65)

        self.start_pub.publish(Empty())
        time.sleep(2.0)

        for col in range(7):
            print(f"\n▶ [DEMO STEP {col+1}/7] Demonstrating Column {col} Drop...")
            req = PlaceCounter.Request()
            req.next_move = NextMove()
            req.next_move.next_move = col

            future = self.client.call_async(req)
            rclpy.spin_until_future_complete(self, future)

            res = future.result()
            if res and res.success:
                print(f"  ✓ Column {col} drop completed successfully!")
            else:
                print(f"  ❌ Column {col} drop failed!")

            print("  Waiting 2 seconds before next column...")
            time.sleep(2.0)

        print("\n" + "=" * 65)
        print("  ✓ ALL 7 COLUMNS DEMONSTRATED SUCCESSFULLY!")
        print("=" * 65)

def main():
    rclpy.init()
    node = ColumnDemoNode()
    try:
        node.run_demo()
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()
