#!/usr/bin/env python3

import rospy
from PyQt5 import QtWidgets, uic, QtGui, QtCore
import sys
import os
from sensor_msgs.msg import Image
from cv_bridge import CvBridge, CvBridgeError
from std_msgs.msg import String

class MinimalGUI(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        # Load the minimal UI file (minimal_gui.ui should now have button_action_2 as well)
        ui_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'minimal_gui.ui')
        if not os.path.exists(ui_file_path):
            print(f"Error: UI file not found at: {ui_file_path}")
            sys.exit(1)

        uic.loadUi(ui_file_path, self)

        # Get widget references (now getting button_action_2 as well)
        self.button_action_1 = self.findChild(QtWidgets.QPushButton, 'start_button') # Renamed to button_action_1
        self.button_action_2 = self.findChild(QtWidgets.QPushButton, 'stop_button') # Added button_action_2
        self.image_display_1 = self.findChild(QtWidgets.QLabel, 'image_display_1')
        self.image_display_2 = self.findChild(QtWidgets.QLabel, 'image_display_2')

        if (self.button_action_1 is None or self.button_action_2 is None or # Added check for button_action_2
            self.image_display_1 is None):
            print("Error: Could not find all widgets in UI file.")
            sys.exit(1)

        self.button_action_1.clicked.connect(self.on_button_action_1_clicked) # Renamed handler
        self.button_action_2.clicked.connect(self.on_button_action_2_clicked) # Added connection for button_action_2

        # Initialize CvBridge, Subscribers, Labels (same as before)
        self.bridge = CvBridge()
        self.image_subscriber_1 = rospy.Subscriber("/usb_cam/image_raw", Image, self.image_callback_1)
        self.image_subscriber_2 = rospy.Subscriber("/c4/board_image", Image, self.image_callback_2)
        self.image_display_1.setText("Waiting for Image...")
        self.image_display_1.setAlignment(QtCore.Qt.AlignCenter)
        self.image_display_1.setMinimumSize(1, 1)
        self.image_display_2.setText("Waiting for Image...")
        self.image_display_2.setAlignment(QtCore.Qt.AlignCenter)
        self.image_display_2.setMinimumSize(1, 1)

        rospy.init_node('minimal_gui_node', anonymous=True)

    def on_button_action_1_clicked(self): # Renamed handler
        print("Button 1 Clicked!")

    def on_button_action_2_clicked(self): # Added handler for button_action_2
        print("Button 2 Clicked!")

    def image_callback_1(self, msg): # Same as before
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        except CvBridgeError as e:
            print(e)
            return

        height, width, channels = cv_image.shape
        bytesPerLine = channels * width
        qImg = QtGui.QImage(cv_image.data, width, height, bytesPerLine, QtGui.QImage.Format_RGB888).rgbSwapped()
        pixmap = QtGui.QPixmap.fromImage(qImg)
        pixmap = pixmap.scaled(self.image_display_1.width(), self.image_display_1.height(), QtCore.Qt.AspectRatioMode.KeepAspectRatio)
        self.image_display_1.setPixmap(pixmap)
        self.image_display_1.setAlignment(QtCore.Qt.AlignCenter)

    def image_callback_2(self, msg): # Same as before
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        except CvBridgeError as e:
            print(e)
            return

        height, width, channels = cv_image.shape
        bytesPerLine = channels * width
        qImg = QtGui.QImage(cv_image.data, width, height, bytesPerLine, QtGui.QImage.Format_RGB888).rgbSwapped()
        pixmap = QtGui.QPixmap.fromImage(qImg)
        pixmap = pixmap.scaled(self.image_display_2.width(), self.image_display_2.height(), QtCore.Qt.AspectRatioMode.KeepAspectRatio)
        self.image_display_2.setPixmap(pixmap)
        self.image_display_2.setAlignment(QtCore.Qt.AlignCenter)


if __name__ == '__main__':
    try:
        app = QtWidgets.QApplication(sys.argv)
        gui = MinimalGUI()
        gui.show()
        sys.exit(app.exec_())
    except rospy.ROSInterruptException:
        pass