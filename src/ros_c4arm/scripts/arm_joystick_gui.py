#!/usr/bin/env python3
"""
Interactive Live Arm Joystick & 7-Slot Calibrator GUI.
Provides D-Pad/Joystick controls to move the arm UP, DOWN, FRONT, BACK, LEFT, RIGHT in real time,
displays live joint angles, and records drop poses for Columns 0 to 6!
"""

import sys
import os
import time
import math
import json
import re

ws_dist = "/home/master26/ros_work/install/local/lib/python3.10/dist-packages"
if os.path.exists(ws_dist) and ws_dist not in sys.path:
    sys.path.insert(0, ws_dist)

ros_dist = "/opt/ros/humble/local/lib/python3.10/dist-packages"
if os.path.exists(ros_dist) and ros_dist not in sys.path:
    sys.path.insert(0, ros_dist)

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from std_msgs.msg import Empty

from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGroupBox,
    QPushButton,
    QLabel,
    QGridLayout,
    QComboBox,
    QTextEdit,
    QMessageBox,
    QFrame,
)
from PyQt5.QtGui import QFont, QColor
from PyQt5.QtCore import Qt, QTimer, pyqtSlot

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

def tick_to_rad(tick): return (tick - 2048) * math.pi / 2048.0
def rad_to_tick(rad):  return max(0, min(4095, int(2048 + rad * 2048.0 / math.pi)))

class ArmJoystickWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ph = None
        self.pkt = None
        self.hardware_connected = False
        self.torque_on = True

        self.current_rads = [0.0, -0.26, -0.01, 0.47, 0.28]  # [j1, j2, j3, j4, gripper]
        self.step_size = 0.02  # Default step in radians (~1.1 deg)

        self.recorded_slots = {}  # {col_idx: [j1, j2, j3, j4]}

        self.init_hardware()
        self.init_ui()

        # Update timer for reading present position when torque is OFF or idle
        self.read_timer = QTimer()
        self.read_timer.timeout.connect(self.read_hardware_positions)
        self.read_timer.start(100)

    def init_hardware(self):
        candidate_ports = ["/dev/ttyACM0", "/dev/ttyACM1", "/dev/ttyUSB0", "/dev/ttyUSB1"]
        try:
            from dynamixel_sdk import PortHandler, PacketHandler
            self.pkt = PacketHandler(2.0)

            for port in candidate_ports:
                if os.path.exists(port):
                    ph = PortHandler(port)
                    if ph.openPort() and ph.setBaudRate(BAUD):
                        self.ph = ph
                        self.hardware_connected = True
                        print(f"Connected to Dynamixel hardware on {port}!")
                        for d_id in JOINT_IDS:
                            self.pkt.write1ByteTxRx(self.ph, d_id, ADDR_TORQUE_ENABLE, 1)
                            self.pkt.write1ByteTxRx(self.ph, d_id, ADDR_LED_ENABLE, 1)
                            self.pkt.write4ByteTxRx(self.ph, d_id, ADDR_GOAL_VELOCITY, 40)
                            self.pkt.write4ByteTxRx(self.ph, d_id, ADDR_GOAL_ACCEL, 10)
                        return

            print("No active serial port (/dev/ttyACM* or /dev/ttyUSB*) found.")
        except Exception as e:
            print(f"Hardware init warning: {e}")

    def init_ui(self):
        self.setWindowTitle("Live Arm Joystick & 7-Column Calibrator")
        self.resize(850, 620)
        self.setStyleSheet("""
            QWidget {
                background-color: #1E1F26;
                color: #E6E8EE;
                font-family: 'Segoe UI', Ubuntu, sans-serif;
                font-size: 13px;
            }
            QGroupBox {
                border: 2px solid #3A3D4D;
                border-radius: 8px;
                margin-top: 12px;
                font-weight: bold;
                color: #58A6FF;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
            QPushButton {
                background-color: #2D313E;
                border: 1px solid #454A5E;
                border-radius: 6px;
                padding: 8px 12px;
                font-weight: bold;
                color: #FFFFFF;
            }
            QPushButton:hover {
                background-color: #3B4052;
                border-color: #58A6FF;
            }
            QPushButton:pressed {
                background-color: #1F6FEB;
            }
            QLabel {
                font-weight: 500;
            }
        """)

        main_layout = QHBoxLayout(self)

        # ── LEFT PANEL: Joystick Controls ──────────────────────────────────────
        left_layout = QVBoxLayout()

        # Step Size Selector
        step_group = QGroupBox("Joystick Step Precision")
        step_box = QHBoxLayout()
        step_box.addWidget(QLabel("Step Size:"))
        self.combo_step = QComboBox()
        self.combo_step.addItems(["0.01 rad (0.6°)", "0.02 rad (1.1°)", "0.05 rad (2.9°)", "0.10 rad (5.7°)"])
        self.combo_step.setCurrentIndex(1)
        self.combo_step.currentIndexChanged.connect(self.on_step_changed)
        step_box.addWidget(self.combo_step)
        step_group.setLayout(step_box)
        left_layout.addWidget(step_group)

        # D-Pad Joystick Grid
        joy_group = QGroupBox("Live Motion Joystick (D-Pad)")
        joy_grid = QGridLayout()

        btn_up      = QPushButton("▲ UP (Shoulder +)")
        btn_down    = QPushButton("▼ DOWN (Shoulder -)")
        btn_front   = QPushButton("⯅ FRONT (Extend)")
        btn_back    = QPushButton("⯆ BACK (Retract)")
        btn_left    = QPushButton("◄ LEFT (Base +)")
        btn_right   = QPushButton("► RIGHT (Base -)")
        btn_w_up    = QPushButton(" Wrist ▲")
        btn_w_down  = QPushButton(" Wrist ▼")

        btn_up.setStyleSheet("background-color: #1F6FEB;")
        btn_down.setStyleSheet("background-color: #1F6FEB;")
        btn_front.setStyleSheet("background-color: #238636;")
        btn_back.setStyleSheet("background-color: #238636;")

        joy_grid.addWidget(btn_up, 0, 1)
        joy_grid.addWidget(btn_left, 1, 0)
        joy_grid.addWidget(btn_right, 1, 2)
        joy_grid.addWidget(btn_down, 2, 1)

        joy_grid.addWidget(btn_front, 0, 3)
        joy_grid.addWidget(btn_back, 2, 3)
        joy_grid.addWidget(btn_w_up, 1, 3)

        joy_group.setLayout(joy_grid)
        left_layout.addWidget(joy_group)

        # Gripper & Torque Control
        grip_group = QGroupBox("Gripper & Torque Control")
        grip_layout = QHBoxLayout()
        btn_grip_open  = QPushButton("✋ OPEN GRIPPER")
        btn_grip_close = QPushButton("✊ CLOSE GRIPPER")
        self.btn_torque  = QPushButton("🟢 TORQUE ON")

        btn_grip_open.clicked.connect(lambda: self.set_gripper(True))
        btn_grip_close.clicked.connect(lambda: self.set_gripper(False))
        self.btn_torque.clicked.connect(self.toggle_torque)

        grip_layout.addWidget(btn_grip_open)
        grip_layout.addWidget(btn_grip_close)
        grip_layout.addWidget(self.btn_torque)
        grip_group.setLayout(grip_layout)
        left_layout.addWidget(grip_group)

        # Connect button signals
        btn_up.clicked.connect(lambda: self.jog_joint(1, +self.step_size))     # Shoulder up
        btn_down.clicked.connect(lambda: self.jog_joint(1, -self.step_size))   # Shoulder down
        btn_left.clicked.connect(lambda: self.jog_joint(0, +self.step_size))   # Base left
        btn_right.clicked.connect(lambda: self.jog_joint(0, -self.step_size))  # Base right
        btn_front.clicked.connect(lambda: self.jog_joint(2, +self.step_size))  # Extend elbow
        btn_back.clicked.connect(lambda: self.jog_joint(2, -self.step_size))   # Retract elbow
        btn_w_up.clicked.connect(lambda: self.jog_joint(3, +self.step_size))   # Wrist up

        # Live Joint Angle Display Box
        joint_group = QGroupBox("Real-time Measured Joint Angles")
        joint_layout = QVBoxLayout()
        self.lbl_j1 = QLabel("Joint 1 (Base)    : 0.000 rad (0.0°)")
        self.lbl_j2 = QLabel("Joint 2 (Shoulder): 0.000 rad (0.0°)")
        self.lbl_j3 = QLabel("Joint 3 (Elbow)   : 0.000 rad (0.0°)")
        self.lbl_j4 = QLabel("Joint 4 (Wrist)   : 0.000 rad (0.0°)")
        self.lbl_j5 = QLabel("Gripper Status    : OPEN (1800 ticks)")

        for lbl in [self.lbl_j1, self.lbl_j2, self.lbl_j3, self.lbl_j4, self.lbl_j5]:
            lbl.setStyleSheet("font-family: monospace; font-size: 13px; color: #7EE787;")
            joint_layout.addWidget(lbl)
        joint_group.setLayout(joint_layout)
        left_layout.addWidget(joint_group)

        main_layout.addLayout(left_layout, stretch=1)

        # ── RIGHT PANEL: Column Slot Calibrator ─────────────────────────────────
        right_layout = QVBoxLayout()
        slot_group = QGroupBox("Record 7 Column Drop Slots (Col 0 to Col 6)")
        slot_grid = QGridLayout()

        self.slot_buttons = []
        self.slot_labels = []

        # Load existing taught positions from config
        existing_cfg = {}
        config_path = os.path.join(os.path.dirname(__file__), "../config/taught_positions.json")
        if os.path.exists(config_path):
            try:
                with open(config_path) as f:
                    existing_cfg = json.load(f)
            except Exception:
                pass

        for c in range(7):
            col_key = f"col{c}"
            if col_key in existing_cfg and "joints" in existing_cfg[col_key]:
                pose = existing_cfg[col_key]["joints"][:4]
                self.recorded_slots[c] = pose
                lbl_text = f"✓ [{pose[0]:+.2f}, {pose[1]:+.2f}, {pose[2]:+.2f}, {pose[3]:+.2f}]"
                lbl_style = "color: #7EE787; font-weight: bold;"
                btn_style = "background-color: #238636;"
            else:
                lbl_text = f"Col {c}: Not Recorded"
                lbl_style = "color: #8B949E;"
                btn_style = "background-color: #30363D;"

            lbl = QLabel(lbl_text)
            lbl.setStyleSheet(lbl_style)
            btn = QPushButton(f"📷 Record Col {c}")
            btn.setStyleSheet(btn_style)
            btn.clicked.connect(lambda checked, col=c: self.record_column_slot(col))

            slot_grid.addWidget(QLabel(f"Column {c}:"), c, 0)
            slot_grid.addWidget(lbl, c, 1)
            slot_grid.addWidget(btn, c, 2)

            self.slot_labels.append(lbl)
            self.slot_buttons.append(btn)

        slot_group.setLayout(slot_grid)
        right_layout.addWidget(slot_group)

        # Save to Driver Button
        btn_save = QPushButton("💾 SAVE ALL RECORDED SLOTS TO DRIVER & CONFIG")
        btn_save.setStyleSheet("background-color: #1F6FEB; font-size: 14px; padding: 12px;")
        btn_save.clicked.connect(self.save_all_slots)
        right_layout.addWidget(btn_save)

        main_layout.addLayout(right_layout, stretch=1)

        self.update_joint_display()

    def on_step_changed(self, idx):
        vals = [0.01, 0.02, 0.05, 0.10]
        self.step_size = vals[idx]

    def read_hardware_positions(self):
        if not self.hardware_connected: return
        try:
            for i, d_id in enumerate(JOINT_IDS):
                tick, res, _ = self.pkt.read4ByteTxRx(self.ph, d_id, ADDR_PRESENT_POSITION)
                if res == 0:
                    if i < 4:
                        self.current_rads[i] = tick_to_rad(tick)
                    else:
                        self.current_rads[4] = tick
            self.update_joint_display()
        except Exception:
            pass

    def update_joint_display(self):
        j = self.current_rads
        self.lbl_j1.setText(f"Joint 1 (Base)    : {j[0]:+.4f} rad ({j[0]*180/math.pi:+.1f}°)")
        self.lbl_j2.setText(f"Joint 2 (Shoulder): {j[1]:+.4f} rad ({j[1]*180/math.pi:+.1f}°)")
        self.lbl_j3.setText(f"Joint 3 (Elbow)   : {j[2]:+.4f} rad ({j[2]*180/math.pi:+.1f}°)")
        self.lbl_j4.setText(f"Joint 4 (Wrist)   : {j[3]:+.4f} rad ({j[3]*180/math.pi:+.1f}°)")
        g_txt = "OPEN (1800)" if j[4] < 2000 else "CLOSED (2250)"
        self.lbl_j5.setText(f"Gripper Status    : {g_txt}")

    def jog_joint(self, joint_idx, delta):
        self.current_rads[joint_idx] += delta
        if self.hardware_connected and self.torque_on:
            d_id = ARM_IDS[joint_idx]
            tick = rad_to_tick(self.current_rads[joint_idx])
            self.pkt.write4ByteTxRx(self.ph, d_id, ADDR_GOAL_POSITION, tick)
        self.update_joint_display()

    def set_gripper(self, open_):
        target = 1800 if open_ else 2250
        self.current_rads[4] = target
        if self.hardware_connected and self.torque_on:
            self.pkt.write4ByteTxRx(self.ph, 15, ADDR_GOAL_POSITION, target)
        self.update_joint_display()

    def toggle_torque(self):
        self.torque_on = not self.torque_on
        if self.hardware_connected:
            val = 1 if self.torque_on else 0
            for d_id in JOINT_IDS:
                self.pkt.write1ByteTxRx(self.ph, d_id, ADDR_TORQUE_ENABLE, val)
                self.pkt.write1ByteTxRx(self.ph, d_id, ADDR_LED_ENABLE, val)

        if self.torque_on:
            self.btn_torque.setText("🟢 TORQUE ON")
            self.btn_torque.setStyleSheet("background-color: #2D313E;")
        else:
            self.btn_torque.setText("🔴 TORQUE OFF (Free Move)")
            self.btn_torque.setStyleSheet("background-color: #DA3633;")

    def record_column_slot(self, col):
        self.read_hardware_positions()
        pose = list(self.current_rads[:4])
        self.recorded_slots[col] = pose

        self.slot_labels[col].setText(f"✓ [{pose[0]:+.2f}, {pose[1]:+.2f}, {pose[2]:+.2f}, {pose[3]:+.2f}]")
        self.slot_labels[col].setStyleSheet("color: #7EE787; font-weight: bold;")
        self.slot_buttons[col].setStyleSheet("background-color: #1F6FEB;")

    def save_all_slots(self):
        if not self.recorded_slots:
            QMessageBox.warning(self, "Warning", "No column slots recorded yet! Move arm and click Record Col X.")
            return

        # Save to taught_positions.json
        config_path = os.path.join(os.path.dirname(__file__), "../config/taught_positions.json")
        data = {}
        if os.path.exists(config_path):
            with open(config_path) as f:
                data = json.load(f)

        for col, pose in self.recorded_slots.items():
            data[f"col{col}"] = {
                "label": f"Column {col} drop position",
                "joints": pose
            }

        with open(config_path, "w") as f:
            json.dump(data, f, indent=2)

        # Update open_manipulator_driver.py file
        driver_file = os.path.join(os.path.dirname(__file__), "open_manipulator_driver.py")
        if os.path.exists(driver_file):
            with open(driver_file, "r") as f:
                content = f.read()

            for col in [0, 3, 6]:
                if col in self.recorded_slots:
                    j = self.recorded_slots[col]
                    pattern = f'DROP_JOINTS_COL{col}\\s*=\\s*\\[[^\\]]+\\]'
                    replacement = f'DROP_JOINTS_COL{col} = [{j[0]:.4f}, {j[1]:.4f}, {j[2]:.4f}, {j[3]:.4f}]'
                    content = re.sub(pattern, replacement, content)

            with open(driver_file, "w") as f:
                f.write(content)

        QMessageBox.information(self, "Saved", f"Successfully saved {len(self.recorded_slots)} column slots to config & driver!")

    def closeEvent(self, event):
        if self.ph and self.hardware_connected:
            self.ph.closePort()
        event.accept()

def main():
    app = QApplication(sys.argv)
    win = ArmJoystickWindow()
    win.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
