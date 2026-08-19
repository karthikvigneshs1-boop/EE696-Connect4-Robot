#!/usr/bin/env python3
"""
test_double.py
PyQt5 GUI application for Connect Four.
Provides game settings configuration, live camera feeds,
real-time 2D board visualisation, and win detection.

Author: Karthik Vignesh Senthilnathan (25254604)
"""

import os
import sys
import time
import json

# Add workspace dist-packages for ros_c4msgs imports
ws_dist = "/home/master26/ros_work/install/local/lib/python3.10/dist-packages"
if os.path.exists(ws_dist) and ws_dist not in sys.path:
    sys.path.insert(0, ws_dist)

ros_dist = "/opt/ros/humble/local/lib/python3.10/dist-packages"
if os.path.exists(ros_dist) and ros_dist not in sys.path:
    sys.path.insert(0, ros_dist)

import rclpy
from rclpy.node import Node
import cv2
from cv_bridge import CvBridge, CvBridgeError
from sensor_msgs.msg import Image
from std_msgs.msg import String, Empty

try:
    from ros_c4msgs.msg import BoardState, MoveMade
    HAS_C4MSGS = True
except ImportError:
    HAS_C4MSGS = False

from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QGroupBox, QRadioButton, QPushButton, QLabel,
    QSizePolicy, QGridLayout, QMessageBox,
)
from PyQt5.QtGui import QPixmap, QImage, QPainter, QColor, QBrush, QPen, QFont
from PyQt5.QtCore import Qt, pyqtSignal, pyqtSlot, QObject, QTimer

ros_node = None

def get_ros_node():
    global ros_node
    if ros_node is None:
        if not rclpy.ok():
            rclpy.init()
        ros_node = rclpy.create_node("game_application_gui_node")
    return ros_node


def check_connect4_win(grid):
    """
    Check for 4-in-a-row on a 6x7 grid.
    Returns (winner, winning_coords).
    winner: 1=Red, 2=Yellow, -1=Draw, 0=Ongoing
    """
    # Horizontal
    for r in range(6):
        for c in range(4):
            v = grid[r][c]
            if v != 0 and v == grid[r][c+1] == grid[r][c+2] == grid[r][c+3]:
                return v, [(r, c), (r, c+1), (r, c+2), (r, c+3)]

    # Vertical
    for r in range(3):
        for c in range(7):
            v = grid[r][c]
            if v != 0 and v == grid[r+1][c] == grid[r+2][c] == grid[r+3][c]:
                return v, [(r, c), (r+1, c), (r+2, c), (r+3, c)]

    # Diagonal /
    for r in range(3):
        for c in range(4):
            v = grid[r][c]
            if v != 0 and v == grid[r+1][c+1] == grid[r+2][c+2] == grid[r+3][c+3]:
                return v, [(r, c), (r+1, c+1), (r+2, c+2), (r+3, c+3)]

    # Diagonal \
    for r in range(3, 6):
        for c in range(4):
            v = grid[r][c]
            if v != 0 and v == grid[r-1][c+1] == grid[r-2][c+2] == grid[r-3][c+3]:
                return v, [(r, c), (r-1, c+1), (r-2, c+2), (r-3, c+3)]

    # Draw check
    total_filled = sum(1 for r in range(6) for c in range(7) if grid[r][c] != 0)
    if total_filled == 42:
        return -1, []

    return 0, []


class Connect4BoardWidget(QWidget):
    """
    Real-time 2D Connect 4 board widget.
    Draws a 6x7 grid with red/yellow/white circles and highlights
    the latest move and winning four-in-a-row.
    """
    updateBoardSignal = pyqtSignal(dict)

    def __init__(self, game_config=None, parent=None):
        super().__init__(parent)
        self.game_config = game_config or {}
        self.grid = [[0 for _ in range(7)] for _ in range(6)]
        self.human_colour = self.game_config.get("human_colour", "red").lower()
        self.robot_colour = self.game_config.get("robot_colour", "yellow").lower()
        self.last_move_text = "Board ready"
        self.last_drop = None
        self.winning_coords = []

        self.updateBoardSignal.connect(self.on_board_update)
        self.setMinimumSize(250, 220)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

    def set_config(self, config):
        self.game_config = config
        self.human_colour = self.game_config.get("human_colour", "red").lower()
        self.robot_colour = self.game_config.get("robot_colour", "yellow").lower()
        self.update()

    def update_from_board_state_msg(self, msg, last_move_info=None):
        p1 = msg.player1
        p2 = msg.player2
        new_grid = [[0 for _ in range(7)] for _ in range(6)]

        for c in range(7):
            for r in range(6):
                bit = 1 << (c * 7 + r)
                if p1 & bit:
                    new_grid[r][c] = 1
                elif p2 & bit:
                    new_grid[r][c] = 2

        data = {"grid": new_grid}
        if last_move_info:
            data["move_text"] = last_move_info.get("text", self.last_move_text)
            data["last_drop"] = last_move_info.get("drop", None)
            data["winning_coords"] = last_move_info.get("winning_coords", [])

        self.updateBoardSignal.emit(data)

    @pyqtSlot(dict)
    def on_board_update(self, data):
        self.grid = data["grid"]
        if "move_text" in data:
            self.last_move_text = data["move_text"]
        if "last_drop" in data:
            self.last_drop = data["last_drop"]
        if "winning_coords" in data:
            self.winning_coords = data["winning_coords"]
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        w = self.width()
        h = self.height()

        # Dark background
        painter.fillRect(0, 0, w, h, QColor(30, 32, 38))

        margin_x = 10
        margin_y = 10
        text_height = 24

        board_w = w - 2 * margin_x
        board_h = h - 2 * margin_y - text_height

        if board_w <= 0 or board_h <= 0:
            return

        aspect = 7.0 / 6.0
        if board_w / float(board_h) > aspect:
            draw_h = board_h
            draw_w = draw_h * aspect
        else:
            draw_w = board_w
            draw_h = draw_w / aspect

        offset_x = margin_x + (board_w - draw_w) / 2.0
        offset_y = margin_y + (board_h - draw_h) / 2.0

        # Blue board background
        board_color = QColor(0, 70, 225)
        painter.setPen(Qt.NoPen)
        painter.setBrush(QBrush(board_color))
        painter.drawRoundedRect(int(offset_x), int(offset_y), int(draw_w), int(draw_h), 8, 8)

        cell_w = draw_w / 7.0
        cell_h = draw_h / 6.0
        radius = min(cell_w, cell_h) * 0.40

        red_color    = QColor(230, 25, 25)
        yellow_color = QColor(255, 215, 0)
        white_color  = QColor(245, 245, 250)

        for r in range(6):
            row_idx = 5 - r  # Row 5 is top, row 0 is bottom
            for c in range(7):
                cx = offset_x + (c + 0.5) * cell_w
                cy = offset_y + (r + 0.5) * cell_h

                val = self.grid[row_idx][c]
                if val == 1:
                    fill_color = red_color
                elif val == 2:
                    fill_color = yellow_color
                else:
                    fill_color = white_color

                painter.setBrush(QBrush(fill_color))
                painter.setPen(QPen(QColor(20, 20, 30), 1))
                painter.drawEllipse(int(cx - radius), int(cy - radius), int(2 * radius), int(2 * radius))

                # Highlight winning tokens with gold ring
                if (row_idx, c) in self.winning_coords:
                    painter.setPen(QPen(QColor(255, 215, 0), 4))
                    painter.setBrush(Qt.NoBrush)
                    painter.drawEllipse(int(cx - radius - 3), int(cy - radius - 3), int(2 * radius + 6), int(2 * radius + 6))
                # Highlight last dropped coin with green ring
                elif self.last_drop == (row_idx, c) and val != 0:
                    painter.setPen(QPen(QColor(0, 255, 120), 3))
                    painter.setBrush(Qt.NoBrush)
                    painter.drawEllipse(int(cx - radius - 2), int(cy - radius - 2), int(2 * radius + 4), int(2 * radius + 4))

        # Status text
        painter.setPen(QPen(QColor(240, 240, 245)))
        font = QFont("DejaVu Sans", 9, QFont.Bold)
        painter.setFont(font)
        text_rect = self.rect()
        text_rect.setTop(int(offset_y + draw_h + 3))
        painter.drawText(text_rect, Qt.AlignHCenter | Qt.AlignTop, self.last_move_text)


class GameSettingsGUI(QWidget):
    """Settings window to configure game options before starting."""
    startGameSignal = pyqtSignal(dict)

    def __init__(self):
        super().__init__()
        self.node = get_ros_node()
        self.config_pub = self.node.create_publisher(String, "/c4/game_config", 1)
        self.start_pub = self.node.create_publisher(Empty, "/c4/start_game", 1)
        self.shutdown_pub = self.node.create_publisher(Empty, "/c4/shut_down_prep", 1)
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Game Settings")
        self.setGeometry(300, 300, 350, 450)

        main_layout = QVBoxLayout(self)

        # Game type selection
        self.group_game_type = QGroupBox("Game Type")
        game_type_layout = QVBoxLayout()
        self.rb_human_vs_robot = QRadioButton("Human vs Robot")
        self.rb_robot_vs_robot = QRadioButton("Robot vs Robot")
        self.rb_human_vs_robot.setChecked(True)
        game_type_layout.addWidget(self.rb_human_vs_robot)
        game_type_layout.addWidget(self.rb_robot_vs_robot)
        self.group_game_type.setLayout(game_type_layout)
        main_layout.addWidget(self.group_game_type)

        # Colour selection
        self.group_counter_colour = QGroupBox("Counter Colour")
        counter_colour_layout = QVBoxLayout()
        self.rb_human_red = QRadioButton("Human Red / Robot Yellow")
        self.rb_human_yellow = QRadioButton("Human Yellow / Robot Red")
        self.rb_human_red.setChecked(True)
        counter_colour_layout.addWidget(self.rb_human_red)
        counter_colour_layout.addWidget(self.rb_human_yellow)
        self.group_counter_colour.setLayout(counter_colour_layout)
        main_layout.addWidget(self.group_counter_colour)

        # Difficulty selection
        self.group_difficulty = QGroupBox("Robot Difficulty")
        difficulty_layout = QVBoxLayout()
        self.rb_easy = QRadioButton("Easy")
        self.rb_hard = QRadioButton("Hard")
        self.rb_impossible = QRadioButton("Impossible")
        self.rb_easy.setChecked(True)
        difficulty_layout.addWidget(self.rb_easy)
        difficulty_layout.addWidget(self.rb_hard)
        difficulty_layout.addWidget(self.rb_impossible)
        self.group_difficulty.setLayout(difficulty_layout)
        main_layout.addWidget(self.group_difficulty)

        # First move selection
        self.group_first_move = QGroupBox("First to Move")
        first_move_layout = QVBoxLayout()
        self.rb_first_human = QRadioButton("Human")
        self.rb_first_robot = QRadioButton("Robot")
        self.rb_first_human.setChecked(True)
        first_move_layout.addWidget(self.rb_first_human)
        first_move_layout.addWidget(self.rb_first_robot)
        self.group_first_move.setLayout(first_move_layout)
        main_layout.addWidget(self.group_first_move)

        main_layout.addStretch(1)

        button_layout = QHBoxLayout()
        self.btn_start = QPushButton("Start")
        self.btn_finish = QPushButton("Finish")
        button_layout.addStretch(1)
        button_layout.addWidget(self.btn_start)
        button_layout.addWidget(self.btn_finish)
        main_layout.addLayout(button_layout)

        self.rb_human_vs_robot.toggled.connect(self.update_options_state)
        self.rb_robot_vs_robot.toggled.connect(self.update_options_state)
        self.btn_start.clicked.connect(self.on_start_clicked)
        self.btn_finish.clicked.connect(self.on_finish_clicked)

        self.update_options_state()
        self.showMaximized()

    @pyqtSlot()
    def update_options_state(self):
        is_human_vs_robot = self.rb_human_vs_robot.isChecked()
        is_robot_vs_robot = self.rb_robot_vs_robot.isChecked()

        self.group_counter_colour.setEnabled(is_human_vs_robot)
        self.group_difficulty.setEnabled(is_human_vs_robot or is_robot_vs_robot)
        self.group_first_move.setEnabled(is_human_vs_robot)
        self.rb_first_human.setEnabled(is_human_vs_robot)

    @pyqtSlot()
    def on_start_clicked(self):
        config = {}
        if self.rb_human_vs_robot.isChecked():
            config["game_type"] = "human_v_robot"
        else:
            config["game_type"] = "robot_v_robot"

        if self.group_counter_colour.isEnabled():
            if self.rb_human_red.isChecked():
                config["human_colour"], config["robot_colour"] = "red", "yellow"
            else:
                config["human_colour"], config["robot_colour"] = "yellow", "red"
        else:
            config["human_colour"], config["robot_colour"] = "red", "red"

        if self.group_difficulty.isEnabled():
            if self.rb_easy.isChecked():
                config["difficulty"] = 1
            elif self.rb_hard.isChecked():
                config["difficulty"] = 2
            else:
                config["difficulty"] = 3
        else:
            config["difficulty"] = 1

        if self.group_first_move.isEnabled():
            if self.rb_first_human.isChecked():
                config["first_move"] = "human_first"
            else:
                config["first_move"] = "robot_first"
        else:
            config["first_move"] = "robot_first"

        self.node.get_logger().info(f"Game config: {config}")

        # Publish config then start signal
        msg = String()
        msg.data = json.dumps(config)
        self.config_pub.publish(msg)
        time.sleep(0.3)

        self.start_pub.publish(Empty())
        self.startGameSignal.emit(config)
        self.close()

    @pyqtSlot()
    def on_finish_clicked(self):
        self.shutdown_pub.publish(Empty())
        time.sleep(1)
        QApplication.instance().quit()

    def closeEvent(self, event):
        event.accept()


class RosSignalEmitter(QObject):
    message_received = pyqtSignal(str)

    def ros_callback(self, msg):
        self.message_received.emit(str(msg.data))


class GameDisplayGUI(QWidget):
    """Main game display with camera feeds, board widget, and controls."""
    restartGameSignal = pyqtSignal()
    updateImageSignal = pyqtSignal(int, QPixmap)
    updateDataSignal = pyqtSignal(int, str)
    game_state_signal_emitter = RosSignalEmitter()

    def __init__(self, game_config):
        super().__init__()
        self.game_config = game_config
        self.node = get_ros_node()
        self.bridge = CvBridge()
        self.image_labels = []
        self.data_labels = []
        self.image_subs = []

        self.start_pub = self.node.create_publisher(Empty, "/c4/start_game", 1)
        self.reset_pub = self.node.create_publisher(Empty, "/c4/reset_all", 1)
        self.shutdown_pub = self.node.create_publisher(Empty, "/c4/shut_down_prep", 1)

        self.last_pixmaps = {}
        self.game_over = False

        # Camera feed topics
        self.image_topic_names = [
            "/usb_cam/image_raw",
            "/c4/board_detections",
            "/camera/camera/color/image_raw",
        ]

        self.game_state_sub = self.node.create_subscription(
            String, "/c4/game_state", self.game_state_signal_emitter.ros_callback, 10
        )

        if HAS_C4MSGS:
            self.board_state_sub = self.node.create_subscription(
                BoardState, "/c4/board_state", self.on_board_state_msg, 10
            )
            self.move_made_sub = self.node.create_subscription(
                MoveMade, "/c4/move_made", self.on_move_made_msg, 10
            )

        self.init_ui()
        self.connect_ros()

        self.start_pub.publish(Empty())
        self.resize(650, 600)
        self.showMaximized()

    def process_win_check(self, grid, move_text):
        winner, winning_coords = check_connect4_win(grid)
        info = {
            "text": move_text,
            "winning_coords": winning_coords
        }

        if winner != 0 and not self.game_over:
            self.game_over = True
            human_col = self.game_config.get("human_colour", "red").lower()

            if winner == -1:
                win_title = "IT'S A DRAW!"
                win_msg = "The board is full — the game ends in a draw."
            else:
                winner_piece_color = "red" if winner == 1 else "yellow"
                if winner_piece_color == human_col:
                    winner_name = "HUMAN PLAYER"
                else:
                    winner_name = "ROBOT ARM"
                win_title = f"{winner_name} WINS!"
                win_msg = f"{winner_name} got 4-in-a-row with {winner_piece_color.upper()} coins!"

            info["text"] = f"{win_title} ({move_text})"
            self.gs_label.setText(f"Game status: GAME OVER — {win_title}")

            QTimer.singleShot(600, lambda: self.show_win_popup(win_title, win_msg))

        return info, winner

    def show_win_popup(self, win_title, win_msg):
        box = QMessageBox(self)
        box.setWindowTitle("Connect 4 - Game Over!")
        box.setText(f"<h2>{win_title}</h2>")
        box.setInformativeText(
            f"<p>{win_msg}</p>"
            "<p>Click <b>OK</b> to continue.</p>"
        )
        box.setIcon(QMessageBox.Information)
        box.setStandardButtons(QMessageBox.Ok)
        box.exec_()

    def on_board_state_msg(self, msg):
        p1 = msg.player1
        p2 = msg.player2
        new_grid = [[0 for _ in range(7)] for _ in range(6)]
        for c in range(7):
            for r in range(6):
                bit = 1 << (c * 7 + r)
                if p1 & bit:
                    new_grid[r][c] = 1
                elif p2 & bit:
                    new_grid[r][c] = 2

        info, _ = self.process_win_check(new_grid, self.c4_board_widget.last_move_text)
        self.c4_board_widget.update_from_board_state_msg(msg, last_move_info=info)

    def on_move_made_msg(self, msg):
        piece_color = "red" if msg.move_made == MoveMade.PLAYER1_MOVE else "yellow"
        human_col = self.game_config.get("human_colour", "red").lower()

        if piece_color == human_col:
            player_label = "Human"
        else:
            player_label = "Robot Arm"

        move_text = f"Last Move: {player_label} dropped {piece_color.upper()} coin"

        p1 = msg.board_state.player1
        p2 = msg.board_state.player2
        new_grid = [[0 for _ in range(7)] for _ in range(6)]
        for c in range(7):
            for r in range(6):
                bit = 1 << (c * 7 + r)
                if p1 & bit:
                    new_grid[r][c] = 1
                elif p2 & bit:
                    new_grid[r][c] = 2

        info, _ = self.process_win_check(new_grid, move_text)
        self.c4_board_widget.update_from_board_state_msg(msg.board_state, last_move_info=info)

    def init_ui(self):
        self.setWindowTitle("Connect 4 - Game Display")

        main_layout = QVBoxLayout(self)
        grid_layout = QGridLayout()

        # Camera feed slots
        camera_positions = [(0, 0), (0, 1), (1, 0)]
        for i, pos in enumerate(camera_positions):
            img_label = QLabel(f"Camera Feed {i + 1}\n({self.image_topic_names[i]})")
            img_label.setAlignment(Qt.AlignCenter)
            img_label.setFrameShape(QLabel.Box)
            img_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
            img_label.setMinimumSize(100, 75)
            grid_layout.addWidget(img_label, pos[0], pos[1])
            self.image_labels.append(img_label)
            self.last_pixmaps[i] = None

        # 2D board widget
        self.c4_board_widget = Connect4BoardWidget(self.game_config, self)
        grid_layout.addWidget(self.c4_board_widget, 1, 1)

        # Config info labels
        data_layout_left = QVBoxLayout()
        data_layout_left.setSpacing(2)
        configs = [
            f"First Move: {self.game_config.get('first_move', 'human_first')}",
            f"Human: {self.game_config.get('human_colour', 'red').upper()} | Robot: {self.game_config.get('robot_colour', 'yellow').upper()}",
            f"Difficulty: {self.game_config.get('difficulty', 1)}",
            f"Game Type: {self.game_config.get('game_type', 'human_v_robot')}",
        ]
        for item in configs:
            data_label = QLabel(item)
            data_label.setFrameShape(QLabel.StyledPanel)
            data_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
            data_layout_left.addWidget(data_label)
            self.data_labels.append(data_label)
        grid_layout.addLayout(data_layout_left, 2, 0, 1, 2)

        # Game status label
        data_layout_right = QVBoxLayout()
        game_status_label = QLabel("Game Status: Standby")
        game_status_label.setFrameShape(QLabel.StyledPanel)
        game_status_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        data_layout_right.addWidget(game_status_label)
        self.gs_label = game_status_label
        grid_layout.addLayout(data_layout_right, 3, 0, 1, 2)

        grid_layout.setRowStretch(0, 3)
        grid_layout.setRowStretch(1, 3)
        grid_layout.setRowStretch(2, 1)
        grid_layout.setColumnStretch(0, 1)
        grid_layout.setColumnStretch(1, 1)

        main_layout.addLayout(grid_layout)

        # Buttons
        button_layout = QHBoxLayout()
        self.btn_end_game = QPushButton("End Game")
        self.btn_restart_game = QPushButton("Restart Game")
        button_layout.addStretch(1)
        button_layout.addWidget(self.btn_end_game)
        button_layout.addWidget(self.btn_restart_game)
        main_layout.addLayout(button_layout)

        self.btn_end_game.clicked.connect(self.on_end_game_clicked)
        self.btn_restart_game.clicked.connect(self.on_restart_game_clicked)
        self.updateImageSignal.connect(self.update_image_label)
        self.updateDataSignal.connect(self.update_data_label)
        self.game_state_signal_emitter.message_received.connect(self.update_game_state)

    def connect_ros(self):
        for i, topic_name in enumerate(self.image_topic_names):
            try:
                callback = lambda msg, index=i: self.image_callback(msg, index)
                sub = self.node.create_subscription(Image, topic_name, callback, 1)
                self.image_subs.append(sub)
            except Exception as e:
                self.node.get_logger().error(f"Failed to subscribe to {topic_name}: {e}")

    def image_callback(self, msg, index):
        if not (0 <= index < len(self.image_labels)):
            return

        label = self.image_labels[index]
        lbl_w = label.width()
        lbl_h = label.height()

        if lbl_w <= 10 or lbl_h <= 10:
            return

        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        except CvBridgeError:
            return

        try:
            resized = cv2.resize(cv_image, (lbl_w, lbl_h), interpolation=cv2.INTER_LINEAR)
            rgb_image = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
            h, w, ch = rgb_image.shape
            bytes_per_line = ch * w
            qt_image = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format_RGB888)
            pixmap = QPixmap.fromImage(qt_image).copy()
            self.last_pixmaps[index] = pixmap
            self.updateImageSignal.emit(index, pixmap)
        except Exception:
            pass

    @pyqtSlot(str)
    def update_game_state(self, text):
        self.gs_label.setText(f"Game status: {text}")

    @pyqtSlot(int, QPixmap)
    def update_image_label(self, index, pixmap):
        if 0 <= index < len(self.image_labels):
            self.image_labels[index].setPixmap(pixmap)

    @pyqtSlot(int, str)
    def update_data_label(self, index, text):
        if 0 <= index < len(self.data_labels):
            self.data_labels[index].setText(f"Data {index + 1}: {text}")

    def resizeEvent(self, event):
        super(GameDisplayGUI, self).resizeEvent(event)
        for index, pixmap in self.last_pixmaps.items():
            if pixmap and 0 <= index < len(self.image_labels):
                self.image_labels[index].setPixmap(pixmap)

    @pyqtSlot()
    def on_end_game_clicked(self):
        self.reset_pub.publish(Empty())
        self.shutdown_pub.publish(Empty())
        time.sleep(1)
        QApplication.instance().quit()

    @pyqtSlot()
    def on_restart_game_clicked(self):
        self.reset_pub.publish(Empty())
        self.restartGameSignal.emit()
        self.close()

    def closeEvent(self, event):
        event.accept()


class ApplicationController:
    """Top-level controller managing settings and game display windows."""

    def __init__(self):
        self.settings_gui = None
        self.game_gui = None
        self.app = None
        self.ros_timer = None

    def spin_ros(self):
        node = get_ros_node()
        if rclpy.ok() and node is not None:
            rclpy.spin_once(node, timeout_sec=0)

    def show_settings(self):
        if self.game_gui:
            self.game_gui.close()
            self.game_gui = None

        self.settings_gui = GameSettingsGUI()
        self.settings_gui.startGameSignal.connect(self.show_game)
        self.settings_gui.show()

    def show_game(self, config):
        self.settings_gui = None
        self.game_gui = GameDisplayGUI(config)
        self.game_gui.restartGameSignal.connect(self.show_settings)
        self.game_gui.show()

    def run(self):
        self.app = QApplication(sys.argv)

        self.ros_timer = QTimer()
        self.ros_timer.timeout.connect(self.spin_ros)
        self.ros_timer.start(30)

        self.show_settings()
        status = self.app.exec_()
        sys.exit(status)


def main():
    try:
        controller = ApplicationController()
        controller.run()
    except Exception as e:
        print(f"Error starting GUI: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
