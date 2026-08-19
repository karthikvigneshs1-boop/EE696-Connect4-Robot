#!/usr/bin/env python3
"""
test_yolo.py
Board state detector using YOLO object detection on a camera feed.
Detects red/yellow/empty slots on a Connect Four board, converts
them to bitboard representation, and publishes move events.

Author: Karthik Vignesh Senthilnathan (25254604)
"""

import os
from ament_index_python.packages import get_package_share_directory
import rclpy
from rclpy.node import Node
from ros_c4msgs.msg import BoardState, MoveMade
from sensor_msgs.msg import Image
from cv_bridge import CvBridge, CvBridgeError
import cv2
import torch
torch.set_num_threads(4)
from ultralytics import YOLO
from std_msgs.msg import String, Empty


class StateValidator:
    """Sliding-window majority voting to filter noisy per-cell detections."""

    def __init__(self, initial_state=None, history_size=5, required_consecutive=2):
        self.last_valid_state = initial_state if initial_state is not None else 6 * [7 * ["empty"]]
        self.history_size = history_size
        self.cell_history = [[[] for _ in range(7)] for _ in range(6)]
        self.pending_state = None
        self.consecutive_count = 0
        self.required_consecutive = required_consecutive

    def get_valid_state(self, current_state):
        if current_state is None:
            return self.last_valid_state, False

        # Per-cell majority vote over recent frames
        smoothed_grid = []
        for r in range(6):
            row_state = []
            for c in range(7):
                cell_val = current_state[r][c]
                hist = self.cell_history[r][c]
                hist.append(cell_val)
                if len(hist) > self.history_size:
                    hist.pop(0)

                counts = {}
                for item in hist:
                    counts[item] = counts.get(item, 0) + 1
                majority_val = max(counts, key=counts.get)
                row_state.append(majority_val)
            smoothed_grid.append(row_state)

        # Require consecutive stable frames before accepting a change
        change_needed = False
        if smoothed_grid == self.pending_state:
            self.consecutive_count += 1
            if self.consecutive_count >= self.required_consecutive:
                if self.pending_state != self.last_valid_state:
                    self.last_valid_state = self.pending_state
                    change_needed = True
        else:
            self.pending_state = smoothed_grid
            self.consecutive_count = 1

        return self.last_valid_state, change_needed


class BoardStateDetectorYOLO(Node):
    def __init__(self):
        super().__init__("board_state_detector_YOLO")

        pkg_share = get_package_share_directory("ros_c4cv")
        onnx_weights = os.path.join(pkg_share, "weights", "april16.onnx")
        pt_weights = os.path.join(pkg_share, "weights", "april16.pt")
        default_weights = onnx_weights if os.path.exists(onnx_weights) else pt_weights

        self.declare_parameter("weights", default_weights)
        self.declare_parameter("confidence_threshold", 0.25)
        self.declare_parameter("camera_topic", "/usb_cam/image_raw")
        self.declare_parameter("board_state_topic", "/c4/board_state")
        self.declare_parameter("detection_hz", 10.0)
        self.declare_parameter("display_detections", True)

        self.weights = self.get_parameter("weights").value
        self.confidence_thresh = self.get_parameter("confidence_threshold").value
        self.camera_topic = self.get_parameter("camera_topic").value
        self.board_state_topic = self.get_parameter("board_state_topic").value
        self.detection_hz = self.get_parameter("detection_hz").value
        self.display_detections = self.get_parameter("display_detections").value

        self.reset_topic = "/c4/reset_all"
        self.start_game_topic = "/c4/start_game"

        try:
            task = "detect" if self.weights.endswith(".onnx") else None
            self.model = YOLO(self.weights, task=task)
        except Exception as e:
            self.get_logger().error(f"Error loading YOLO model ({self.weights}): {e}")
            return

        self.class_names = self.model.names
        self.target_classes = ['Red Piece', 'Yellow Piece', 'No Piece']
        self.target_class_ids = [
            cid for cid, cname in self.class_names.items() if cname in self.target_classes
        ]

        self.bridge = CvBridge()
        self.latest_image = None
        self.is_processing = False

        self.camera_image_sub = self.create_subscription(
            Image, self.camera_topic, self.image_cb, 1
        )
        self.reset_sub = self.create_subscription(
            Empty, self.reset_topic, self.reset_state_cb, 1
        )
        self.start_game_sub = self.create_subscription(
            Empty, self.start_game_topic, self.reset_state_cb, 1
        )

        self.board_state_pub = self.create_publisher(BoardState, self.board_state_topic, 10)
        self.board_cleared_pub = self.create_publisher(String, "/c4/board_cleared", 1)
        self.move_made_pub = self.create_publisher(MoveMade, "/c4/move_made", 1)
        self.detections_image_pub = self.create_publisher(Image, "/c4/board_detections", 1)

        self.reset_state()

        self.get_logger().info(f"YOLO detector ready — weights: {self.weights}")
        self.get_logger().info(f"Subscribed to {self.camera_topic}, publishing on {self.board_state_topic}")

        timer_period = 1.0 / self.detection_hz
        self.timer = self.create_timer(timer_period, self.timer_cb)

    def timer_cb(self):
        if self.is_processing:
            return
        self.is_processing = True
        try:
            self.detect_board_state()
            if self.red_state is not None and self.yellow_state is not None:
                msg = BoardState()
                msg.player1 = int(self.red_state)
                msg.player2 = int(self.yellow_state)
                msg.heights = list(self.heights_state) if self.heights_state is not None else [0, 7, 14, 21, 28, 35, 42]
                self.board_state_pub.publish(msg)
        finally:
            self.is_processing = False

    def reset_state_cb(self, msg):
        self.reset_state()

    def reset_state(self):
        self.board_state = None
        self.heights_state = None
        self.red_state = None
        self.yellow_state = None
        self.initial_board_state = 6 * [7 * ["empty"]]
        self.validator = StateValidator(initial_state=self.initial_board_state)
        self.any_move_made = False
        self.previous_move = 2

    def image_cb(self, msg):
        try:
            self.latest_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        except CvBridgeError as e:
            self.get_logger().error(f"CvBridge error: {e}")

    def detect_board_state(self):
        if self.latest_image is not None:
            results = self.model(self.latest_image, verbose=False, imgsz=480)
            if self.display_detections:
                self.display_bounding_boxes(results, self.latest_image)
            self.board_state_from_detections(results)

            if self.board_state == self.initial_board_state and self.any_move_made:
                temp_msg = String()
                temp_msg.data = "Board cleared."
                self.board_cleared_pub.publish(temp_msg)

            if self.board_state is None:
                return

            self.board_state, change_needed = self.validator.get_valid_state(self.board_state)
            self.board_state_to_num(self.board_state)

            if change_needed:
                self.any_move_made = True
                move_made_msg = MoveMade()
                temp_state = BoardState()
                temp_state.player1 = int(self.red_state)
                temp_state.player2 = int(self.yellow_state)
                temp_state.heights = list(self.heights_state) if self.heights_state is not None else [0, 7, 14, 21, 28, 35, 42]

                # Determine which player moved by comparing bit counts
                red_bits = bin(self.red_state).count('1')
                yellow_bits = bin(self.yellow_state).count('1')
                prev_red_bits = bin(getattr(self, 'prev_red_state', 0)).count('1')
                prev_yellow_bits = bin(getattr(self, 'prev_yellow_state', 0)).count('1')

                if red_bits > prev_red_bits:
                    move_made_msg.move_made = move_made_msg.PLAYER1_MOVE
                elif yellow_bits > prev_yellow_bits:
                    move_made_msg.move_made = move_made_msg.PLAYER2_MOVE
                else:
                    move_made_msg.move_made = move_made_msg.PLAYER1_MOVE

                self.prev_red_state = self.red_state
                self.prev_yellow_state = self.yellow_state
                move_made_msg.board_state = temp_state
                self.move_made_pub.publish(move_made_msg)

    def board_state_from_detections(self, results):
        if not results or not len(results[0].boxes):
            return

        boxes = results[0].boxes.data.tolist()
        filtered = [b for b in boxes if int(b[5]) in self.target_class_ids]

        if len(filtered) < 42:
            return

        # Take top 42 highest-confidence detections for the 6x7 grid
        top42 = sorted(filtered, key=lambda b: b[4], reverse=True)[:42]

        # Sort into rows by Y coordinate, then columns by X within each row
        sorted_by_y = sorted(top42, key=lambda b: (b[1] + b[3]) / 2.0)

        grid = []
        for r in range(6):
            row_boxes = sorted_by_y[r * 7 : (r + 1) * 7]
            row_sorted_x = sorted(row_boxes, key=lambda b: (b[0] + b[2]) / 2.0)

            row_state = []
            for b in row_sorted_x:
                name = self.class_names[int(b[5])]
                if name == 'Red Piece':
                    row_state.append("red")
                elif name == 'Yellow Piece':
                    row_state.append("yellow")
                else:
                    row_state.append("empty")
            grid.append(row_state)

        self.board_state = grid

    def display_bounding_boxes(self, results, image):
        annotated = image.copy()
        for result in results[0].boxes.data:
            x1, y1, x2, y2, confidence, class_id = result

            if int(class_id) in self.target_class_ids and float(confidence) > self.confidence_thresh:
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                cv2.rectangle(annotated, (x1, y1), (x2, y2), (0, 255, 0), 1)

                name = self.class_names[int(class_id)]
                label = "E" if name == 'No Piece' else ("Y" if name == 'Yellow Piece' else "R")

                (text_width, text_height), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
                cv2.rectangle(annotated, (x1, y1 - 20), (x1 + text_width, y1), (0, 0, 0), -1)
                cv2.putText(annotated, label, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

        self.detections_image_pub.publish(self.bridge.cv2_to_imgmsg(annotated, "bgr8"))

    def board_state_to_num(self, board_state):
        """Convert the 6x7 grid to bitboard representation for player1 (red) and player2 (yellow)."""
        self.red_state = 0
        self.yellow_state = 0
        self.heights_state = [0, 7, 14, 21, 28, 35, 42]

        for col in range(7):
            pieces_in_col = 0
            for row in range(6):
                cell = board_state[row][col]
                if cell == "red":
                    cell_index = (5 - row) + (col * 7)
                    self.red_state |= (1 << cell_index)
                    pieces_in_col += 1
                elif cell == "yellow":
                    cell_index = (5 - row) + (col * 7)
                    self.yellow_state |= (1 << cell_index)
                    pieces_in_col += 1
            self.heights_state[col] = (col * 7) + pieces_in_col


def main(args=None):
    rclpy.init(args=args)
    node = BoardStateDetectorYOLO()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
