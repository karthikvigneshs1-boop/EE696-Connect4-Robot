#!/usr/bin/env python3
"""
Reset 10-Coin Stack Counter.
Publishes /c4/reset_coin_stack to reset arm pickup height back to top coin (Coin #1).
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
from std_msgs.msg import Empty

def main():
    rclpy.init()
    node = rclpy.create_node("reset_coin_stack_node")
    pub = node.create_publisher(Empty, "/c4/reset_coin_stack", 10)
    time.sleep(0.5)

    pub.publish(Empty())
    print("✓ Sent reset signal: Coin stack counter reset to 0 (Coin #1 top coin).")
    time.sleep(0.5)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
