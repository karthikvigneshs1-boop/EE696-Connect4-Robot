#!/usr/bin/env python3
"""
ROS 2 Pick & Place Integration Test:
Sends /c4/start_game signal (moves arm from Home -> Observation Pose),
then calls /c4/place_counter service for Column 3 (picks coin & drops into Column 3).
"""

import sys
import os
import time

# Auto-add workspace dist-packages so ros_c4msgs imports without manual environment setup
ws_dist = "/home/master26/ros_work/install/local/lib/python3.10/dist-packages"
if os.path.exists(ws_dist) and ws_dist not in sys.path:
    sys.path.insert(0, ws_dist)

ros_dist = "/opt/ros/humble/local/lib/python3.10/dist-packages"
if os.path.exists(ros_dist) and ros_dist not in sys.path:
    sys.path.insert(0, ros_dist)

import rclpy
from rclpy.node import Node
from std_msgs.msg import Empty
from ros_c4msgs.srv import PlaceCounter
from ros_c4msgs.msg import NextMove

class DirectArmTester(Node):
    def __init__(self):
        super().__init__("direct_arm_tester")
        self.start_pub = self.create_publisher(Empty, "/c4/start_game", 10)
        self.place_cli = self.create_client(PlaceCounter, "/c4/place_counter")

    def test_sequence(self, column=3):
        self.get_logger().info("[Tester] Step 1: Publishing /c4/start_game -> Arm moving to Observation Pose...")
        for _ in range(5):
            self.start_pub.publish(Empty())
            time.sleep(0.1)

        self.get_logger().info("[Tester] Waiting 3 seconds at Observation Pose...")
        time.sleep(3.0)

        self.get_logger().info(f"[Tester] Step 2: Calling /c4/place_counter service for Column {column}...")
        if not self.place_cli.wait_for_service(timeout_sec=5.0):
            self.get_logger().error("[Tester] /c4/place_counter service NOT AVAILABLE! Check if open_manipulator_driver is running.")
            return False

        req = PlaceCounter.Request()
        req.next_move.next_move = column
        future = self.place_cli.call_async(req)
        rclpy.spin_until_future_complete(self, future, timeout_sec=60.0)

        if future.result() is not None:
            self.get_logger().info(f"[Tester] ✅ Pick & Place for Column {column} COMPLETED SUCCESSFULLY!")
            return True
        else:
            self.get_logger().error("[Tester] Service call failed or timed out.")
            return False

def main(args=None):
    column = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    rclpy.init(args=args)
    tester = DirectArmTester()
    tester.test_sequence(column)
    tester.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
