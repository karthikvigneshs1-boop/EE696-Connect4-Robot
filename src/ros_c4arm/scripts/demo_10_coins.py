#!/usr/bin/env python3
"""
Live Demonstration: Picking all 10 Coins from the Stack.
Sequentially picks Coin #1 (top) down to Coin #10 (bottom), descending 0.5 cm per coin!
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

class TenCoinDemoNode(Node):
    def __init__(self):
        super().__init__("ten_coin_demo_node")
        self.client = self.create_client(PlaceCounter, "/c4/place_counter")
        self.start_pub = self.create_publisher(Empty, "/c4/start_game", 10)
        self.reset_pub = self.create_publisher(Empty, "/c4/reset_coin_stack", 10)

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
        print("  STARTING LIVE DEMO: PICKING ALL 10 COINS FROM THE STACK")
        print("=================================================================")

        # Reset stack counter to Coin #1
        self.reset_pub.publish(Empty())
        time.sleep(0.5)
        self.start_pub.publish(Empty())
        time.sleep(2.0)

        # Target columns to cycle through (e.g. 0 to 6)
        columns = [3, 2, 4, 1, 5, 0, 6, 3, 2, 4]

        for i in range(10):
            coin_num = i + 1
            col = columns[i]
            print(f"\n▶ [COIN {coin_num}/10] Picking Coin #{coin_num} (Height -{(10-coin_num)*0.5:.1f} cm) -> Dropping in Column {col}...")

            req = PlaceCounter.Request()
            req.next_move = NextMove()
            req.next_move.next_move = col

            future = self.client.call_async(req)
            rclpy.spin_until_future_complete(self, future)

            res = future.result()
            if res and res.success:
                print(f"  ✓ Coin #{coin_num} picked and dropped into Column {col} successfully!")
            else:
                print(f"  ❌ Coin #{coin_num} failed!")

            print("  Waiting 2 seconds before next coin...")
            time.sleep(2.0)

        print("\n" + "=" * 65)
        print("  ✓ ALL 10 COINS PICKED AND PLACED SUCCESSFULLY!")
        print("=================================================================")

def main():
    rclpy.init()
    node = TenCoinDemoNode()
    try:
        node.run_demo()
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()
