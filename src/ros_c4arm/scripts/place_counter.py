#!/usr/bin/env python3

import sys
import time
import math
import rclpy
from rclpy.node import Node
import geometry_msgs.msg
from std_msgs.msg import Empty
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from ros_c4msgs.srv import PlaceCounter

try:
    from open_manipulator_msgs.srv import SetJointPosition, SetKinematicsPose
    HAS_OPEN_MANIPULATOR_MSGS = True
except ImportError:
    HAS_OPEN_MANIPULATOR_MSGS = False


class CounterPlacer(Node):
    def __init__(self):
        super().__init__("counter_placer")

        self.declare_parameter("robot_colour", "red")
        self.declare_parameter("use_fixed_pickup", True)
        self.declare_parameter("fixed_pickup_x", 0.18)
        self.declare_parameter("fixed_pickup_y", -0.18)
        self.declare_parameter("fixed_pickup_z", 0.0)

        # Service provided for game controller
        self.provided_service = self.create_service(
            PlaceCounter,
            "/c4/place_counter",
            self.place_counter_cb
        )

        # Subscriptions for GUI / game lifecycle events
        self.start_game_sub = self.create_subscription(
            Empty,
            "/c4/start_game",
            self.start_game_cb,
            10
        )
        self.reset_sub = self.create_subscription(
            Empty,
            "/c4/reset_all",
            self.reset_cb,
            10
        )
        self.shutdown_sub = self.create_subscription(
            Empty,
            "/c4/shut_down_prep",
            self.rest_position_cb,
            1
        )

        # Joint trajectory publishers for direct trajectory control
        self.arm_traj_pub = self.create_publisher(
            JointTrajectory,
            "/arm_controller/joint_trajectory",
            10
        )
        self.robot_cmd_pub = self.create_publisher(
            JointTrajectory,
            "/joint_trajectory_controller/joint_trajectory",
            10
        )

        # OpenManipulator service clients if available
        if HAS_OPEN_MANIPULATOR_MSGS:
            self.joint_space_client = self.create_client(
                SetJointPosition, "/goal_joint_space_path"
            )
            self.task_space_client = self.create_client(
                SetKinematicsPose, "/goal_task_space_path_position_only"
            )
            self.tool_control_client = self.create_client(
                SetJointPosition, "/goal_tool_control"
            )

        self.column_y_positions = [
             0.092,  # column 0
             0.060,  # column 1
             0.032,  # column 2
             0.000,  # column 3
            -0.032,  # column 4
            -0.062,  # column 5
            -0.092   # column 6
        ]

        self.get_logger().info("[CounterPlacer] Initialised successfully for ROS 2.")
        
        # On node launch, move arm to observation pose
        self.go_to_observation_pose()

    def start_game_cb(self, msg):
        self.get_logger().info("[CounterPlacer] Received start_game signal -> Moving arm to Observation Pose.")
        self.go_to_observation_pose()

    def reset_cb(self, msg):
        self.get_logger().info("[CounterPlacer] Received reset_all signal -> Moving arm to Observation Pose.")
        self.go_to_observation_pose()

    def rest_position_cb(self, msg):
        self.get_logger().info("[CounterPlacer] Received shutdown prep -> Moving arm to Rest Position.")
        self.go_to_rest_pose()

    def go_to_observation_pose(self):
        """Observation pose positions the arm high out of camera view."""
        self.get_logger().info("[CounterPlacer] Moving arm to OBSERVATION POSE...")
        joint_positions = [0.0, -0.877, 0.265, 1.914]  # joint1..4 (rad)
        self.send_joint_trajectory(joint_positions, duration_sec=2.0)

        if HAS_OPEN_MANIPULATOR_MSGS and self.joint_space_client.service_is_ready():
            req = SetJointPosition.Request()
            req.planning_group = "arm"
            req.joint_position.joint_name = ["joint1", "joint2", "joint3", "joint4"]
            req.joint_position.position = joint_positions
            req.path_time = 2.0
            self.joint_space_client.call_async(req)

    def go_to_rest_pose(self):
        self.get_logger().info("[CounterPlacer] Moving arm to REST POSE...")
        joint_positions = [0.0, 0.0, 0.0, 0.0]
        self.send_joint_trajectory(joint_positions, duration_sec=2.0)

    def send_joint_trajectory(self, joint_positions, duration_sec=2.0):
        traj = JointTrajectory()
        traj.joint_names = ["joint1", "joint2", "joint3", "joint4"]

        point = JointTrajectoryPoint()
        point.positions = [float(p) for p in joint_positions]
        point.time_from_start.sec = int(duration_sec)
        point.time_from_start.nanosec = int((duration_sec - int(duration_sec)) * 1e9)

        traj.points = [point]
        self.arm_traj_pub.publish(traj)
        self.robot_cmd_pub.publish(traj)

    def place_counter_cb(self, request, response):
        column = request.next_move.next_move
        self.get_logger().info(f"[CounterPlacer] Performing pick & place sequence for Column {column}...")

        # 1. Move to pickup position
        self.get_logger().info("[CounterPlacer] Step 1: Moving to Counter Pickup spot...")
        pickup_joints = [1.155, 0.816, 0.048, 0.652]
        self.send_joint_trajectory(pickup_joints, duration_sec=2.5)

        # 2. Move to drop column
        if 0 <= column <= 6:
            target_y = self.column_y_positions[column]
            self.get_logger().info(f"[CounterPlacer] Step 2: Moving over Column {column} (y={target_y})...")
            col_angle = math.atan2(target_y, 0.238)
            drop_joints = [col_angle, 0.2, 0.2, 1.2]
            self.send_joint_trajectory(drop_joints, duration_sec=2.5)

        # 3. Return to Observation Pose
        self.get_logger().info("[CounterPlacer] Step 3: Returning to Observation Pose...")
        self.go_to_observation_pose()

        response.success = True
        return response


def main(args=None):
    rclpy.init(args=args)
    node = CounterPlacer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
