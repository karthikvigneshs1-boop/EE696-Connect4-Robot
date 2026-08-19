#!/usr/bin/env python3
"""
open_manipulator_driver.py
Directly drives the OpenManipulator-X arm via Dynamixel SDK.
Handles pick-and-place for Connect Four coin placement using
taught joint positions and linear interpolation between columns.

Author: Karthik Vignesh Senthilnathan (25254604)
"""

import math
import time
import sys
import os
import json

ws_dist = "/home/master26/ros_work/install/local/lib/python3.10/dist-packages"
if os.path.exists(ws_dist) and ws_dist not in sys.path:
    sys.path.insert(0, ws_dist)

ros_dist = "/opt/ros/humble/local/lib/python3.10/dist-packages"
if os.path.exists(ros_dist) and ros_dist not in sys.path:
    sys.path.insert(0, ros_dist)

import rclpy
from rclpy.node import Node
from std_msgs.msg import Empty
from sensor_msgs.msg import JointState
from trajectory_msgs.msg import JointTrajectory
from ros_c4msgs.srv import PlaceCounter

try:
    from dynamixel_sdk import *
    HAS_DYNAMIXEL = True
except ImportError:
    HAS_DYNAMIXEL = False


# Dynamixel XL430 control table addresses
ADDR_TORQUE_ENABLE = 64
ADDR_LED_ENABLE = 65
ADDR_GOAL_VELOCITY = 112
ADDR_GOAL_ACCEL = 108
ADDR_GOAL_POSITION = 116
ADDR_PRESENT_POSITION = 132

# Servo IDs: 11=Base, 12=Shoulder, 13=Elbow, 14=Wrist, 15=Gripper
JOINT_IDS = [11, 12, 13, 14, 15]

# Column Y positions (metres)
COLUMN_Y = [
    +0.092,  # col 0 (leftmost)
    +0.060,  # col 1
    +0.032,  # col 2
     0.000,  # col 3 (centre)
    -0.032,  # col 4
    -0.062,  # col 5
    -0.092,  # col 6 (rightmost)
]

# Taught drop positions for each reference column
DROP_JOINTS_COL0 = [0.3758, 0.1212, -0.3497, 0.3528]
DROP_JOINTS_COL3 = [0.0337, -0.0445, -0.2163, 0.3774]
HIGH_JOINTS_COL3 = [0.1565, -0.2623, -0.2010, 0.7072]
DROP_JOINTS_COL6 = [-0.2838, 0.0936, -0.3421, 0.4096]
PICKUP_JOINTS    = [1.0170, 0.7685, 0.2025, 0.5200]

# Height offset applied to drop pose (negative = gripper higher)
DROP_J2_HEIGHT_OFFSET = -0.08


def rad_to_tick(rad):
    tick = int(2048 + (rad * 2048.0 / math.pi))
    return max(0, min(4095, tick))


def tick_to_rad(tick):
    return (tick - 2048) * math.pi / 2048.0


class OpenManipulatorDriver(Node):
    def __init__(self):
        super().__init__("open_manipulator_driver")

        self.declare_parameter("port", "/dev/ttyACM0")
        self.declare_parameter("baudrate", 1000000)
        self.declare_parameter("fixed_pickup_x", 0.18)
        self.declare_parameter("fixed_pickup_y", -0.18)

        self.port_name = self.get_parameter("port").value
        self.baudrate = self.get_parameter("baudrate").value

        self.port_handler = None
        self.packet_handler = None
        self.connected = False

        self.init_dynamixel()

        # Place counter service
        self.place_srv = self.create_service(
            PlaceCounter, "/c4/place_counter", self.place_counter_cb
        )

        # Lifecycle subscriptions
        self.start_game_sub = self.create_subscription(
            Empty, "/c4/start_game", self.start_game_cb, 10
        )
        self.reset_sub = self.create_subscription(
            Empty, "/c4/reset_all", self.reset_cb, 10
        )
        self.shutdown_sub = self.create_subscription(
            Empty, "/c4/shut_down_prep", self.rest_cb, 1
        )

        # Joint states publisher
        self.joint_state_pub = self.create_publisher(JointState, "/joint_states", 10)
        self.timer = self.create_timer(0.1, self.publish_joint_states)

        self.get_logger().info("Arm driver ready")

        # Load recorded drop trajectory
        self.recorded_waypoints = []
        candidate_paths = [
            "/home/master26/ros_work/src/ros_c4arm/config/recorded_drop_trajectory.json",
            os.path.join(os.path.dirname(__file__), "../config/recorded_drop_trajectory.json"),
            os.path.expanduser("~/ros_work/src/ros_c4arm/config/recorded_drop_trajectory.json"),
        ]
        rec_path = None
        for p in candidate_paths:
            if os.path.exists(p):
                rec_path = p
                break

        if rec_path:
            try:
                with open(rec_path) as f:
                    rec_data = json.load(f)
                all_wps = rec_data.get("waypoints", [])
                pickup_idx = 0
                for i, wp in enumerate(all_wps):
                    if wp[0] > 0.5:
                        pickup_idx = i
                        break
                self.recorded_waypoints = all_wps[pickup_idx:]
                self.get_logger().info(f"Loaded {len(self.recorded_waypoints)} drop waypoints from {rec_path}")
            except Exception as e:
                self.get_logger().warn(f"Could not load recorded trajectory: {e}")
        else:
            self.get_logger().warn("recorded_drop_trajectory.json not found")

        # Load taught positions
        self.taught_positions = {}
        taught_paths = [
            "/home/master26/ros_work/src/ros_c4arm/config/taught_positions.json",
            os.path.join(os.path.dirname(__file__), "../config/taught_positions.json"),
            os.path.expanduser("~/ros_work/src/ros_c4arm/config/taught_positions.json"),
        ]
        for tp in taught_paths:
            if os.path.exists(tp):
                try:
                    with open(tp) as f:
                        self.taught_positions = json.load(f)
                    self.get_logger().info(f"Loaded taught positions from {tp}")
                except Exception as e:
                    self.get_logger().warn(f"Could not load taught positions: {e}")
                break

        self.go_to_home_pose()

    def init_dynamixel(self):
        if not HAS_DYNAMIXEL:
            self.get_logger().error("dynamixel_sdk not available!")
            return

        self.port_handler = PortHandler(self.port_name)
        self.packet_handler = PacketHandler(2.0)

        if not self.port_handler.openPort():
            self.get_logger().error(f"Failed to open port {self.port_name}")
            return
        if not self.port_handler.setBaudRate(self.baudrate):
            self.get_logger().error(f"Failed to set baudrate {self.baudrate}")
            return

        self.connected = True
        self.get_logger().info(f"Connected to arm on {self.port_name} at {self.baudrate} baud")

        for d_id in JOINT_IDS:
            # Check and clear hardware errors
            hw_error, result, _ = self.packet_handler.read1ByteTxRx(self.port_handler, d_id, 70)
            if result == COMM_SUCCESS and hw_error != 0:
                self.get_logger().warn(f"Servo {d_id} has error {hw_error}, rebooting")
                self.packet_handler.reboot(self.port_handler, d_id)
                time.sleep(1.0)

            self.packet_handler.write1ByteTxRx(self.port_handler, d_id, ADDR_TORQUE_ENABLE, 1)
            self.packet_handler.write1ByteTxRx(self.port_handler, d_id, ADDR_LED_ENABLE, 1)
            self.packet_handler.write4ByteTxRx(self.port_handler, d_id, ADDR_GOAL_VELOCITY, 40)
            self.packet_handler.write4ByteTxRx(self.port_handler, d_id, ADDR_GOAL_ACCEL, 10)

        self.get_logger().info("Torque enabled, speed set (vel=40, accel=10)")

    def start_game_cb(self, msg):
        self.get_logger().info("Game started — moving to observation pose")
        self.go_to_observation_pose()

    def reset_cb(self, msg):
        self.get_logger().info("Reset — moving to home pose")
        self.go_to_home_pose()

    def rest_cb(self, msg):
        self.get_logger().info("End game — moving to home pose")
        self.go_to_home_pose()

    def go_to_observation_pose(self, open_gripper=True):
        obs_rads = [0.0, -0.877, 0.265, 1.914]
        self.move_joints(obs_rads)
        if open_gripper:
            self.set_gripper(open_gripper=True)

    def go_to_home_pose(self):
        # Arm folded down, out of the way
        home_rads = [-0.0721, -1.7840, 1.5248, 0.4725]
        self.move_joints(home_rads)
        self.set_gripper(open_gripper=True)

    def move_joints(self, rads_list, timeout_sec=4.0):
        if not self.connected:
            return
        ticks = [rad_to_tick(r) for r in rads_list[:4]]
        for i, tick in enumerate(ticks):
            d_id = JOINT_IDS[i]
            self.packet_handler.write4ByteTxRx(self.port_handler, d_id, ADDR_GOAL_POSITION, tick)

        start_time = time.time()
        while (time.time() - start_time) < timeout_sec:
            all_arrived = True
            for i, target_tick in enumerate(ticks):
                d_id = JOINT_IDS[i]
                pos, result, _ = self.packet_handler.read4ByteTxRx(self.port_handler, d_id, ADDR_PRESENT_POSITION)
                if result == COMM_SUCCESS and abs(pos - target_tick) > 35:
                    all_arrived = False
                    break
            if all_arrived:
                break
            time.sleep(0.08)
        time.sleep(0.3)

    def set_gripper(self, open_gripper=True, timeout_sec=3.0):
        if not self.connected:
            return
        # Open=1800 ticks, Close=2250 ticks (firm grip on coin)
        gripper_tick = 1800 if open_gripper else 2250
        self.packet_handler.write4ByteTxRx(self.port_handler, 15, ADDR_GOAL_POSITION, gripper_tick)

        start_time = time.time()
        prev_pos = -1
        stuck_count = 0
        while (time.time() - start_time) < timeout_sec:
            pos, result, _ = self.packet_handler.read4ByteTxRx(self.port_handler, 15, ADDR_PRESENT_POSITION)
            if result == COMM_SUCCESS:
                if open_gripper:
                    if abs(pos - 1800) < 40:
                        break
                else:
                    if pos >= 2200 or (abs(pos - prev_pos) < 3 and prev_pos != -1):
                        stuck_count += 1
                        if stuck_count >= 3 or pos >= 2230:
                            break
                    else:
                        stuck_count = 0
                prev_pos = pos
            time.sleep(0.08)
        time.sleep(0.5)

    def place_counter_cb(self, request, response):
        """Pick a coin from the dispenser and place it in the target column."""
        column = request.next_move.next_move
        self.get_logger().info(f"Pick and place for column {column}")

        # 1. Open gripper and move to pickup position
        self.set_gripper(open_gripper=True)
        self.move_joints(PICKUP_JOINTS)
        self.set_gripper(open_gripper=False)

        # 2. Lift high out of dispenser
        lift_j = [PICKUP_JOINTS[0], -0.85, 0.25, 1.70]
        self.move_joints(lift_j)

        # 3. Navigate to target column and drop
        if 0 <= column <= 6:
            # Try to reload taught positions in case they were updated
            config_path = "/home/master26/ros_work/src/ros_c4arm/config/taught_positions.json"
            if os.path.exists(config_path):
                try:
                    with open(config_path) as f:
                        self.taught_positions = json.load(f)
                except Exception:
                    pass

            col_key = f"col{column}"
            if hasattr(self, 'taught_positions') and col_key in self.taught_positions:
                # Use exact taught pose for this column
                drop_j = list(self.taught_positions[col_key]["joints"][:4])
            else:
                # Interpolate between col0 and col3 or col3 and col6
                if column <= 3:
                    t = column / 3.0
                    drop_j = [
                        DROP_JOINTS_COL0[i] + t * (DROP_JOINTS_COL3[i] - DROP_JOINTS_COL0[i])
                        for i in range(4)
                    ]
                else:
                    t = (column - 3) / 3.0
                    drop_j = [
                        DROP_JOINTS_COL3[i] + t * (DROP_JOINTS_COL6[i] - DROP_JOINTS_COL3[i])
                        for i in range(4)
                    ]

            # Apply height offset
            drop_j[1] += DROP_J2_HEIGHT_OFFSET

            col_angle = drop_j[0]
            high_above_col = [col_angle, -0.85, 0.25, 1.70]
            high_aligned_col = [col_angle, -0.85, drop_j[2], drop_j[3]]
            pre_drop_j = [col_angle, drop_j[1] - 0.20, drop_j[2], drop_j[3]]

            # Approach: rotate above column, align wrist, descend
            self.move_joints(high_above_col)
            self.move_joints(high_aligned_col)
            self.move_joints(pre_drop_j)
            self.move_joints(drop_j)

            # Release coin
            self.set_gripper(open_gripper=True)

            # Retract straight up
            self.move_joints(pre_drop_j)
            self.move_joints(high_aligned_col)
            self.move_joints(high_above_col)

        # Return to observation pose
        self.go_to_observation_pose()
        self.get_logger().info("Move complete, back to observation pose")

        response.success = True
        return response

    def publish_joint_states(self):
        if not self.connected:
            return
        js = JointState()
        js.header.stamp = self.get_clock().now().to_msg()
        js.name = ["joint1", "joint2", "joint3", "joint4", "gripper"]

        positions = []
        for d_id in JOINT_IDS:
            pos, result, _ = self.packet_handler.read4ByteTxRx(self.port_handler, d_id, ADDR_PRESENT_POSITION)
            if result == COMM_SUCCESS:
                positions.append(tick_to_rad(pos))
            else:
                positions.append(0.0)
        js.position = positions
        self.joint_state_pub.publish(js)


def main(args=None):
    rclpy.init(args=args)
    driver = OpenManipulatorDriver()
    rclpy.spin(driver)
    driver.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
