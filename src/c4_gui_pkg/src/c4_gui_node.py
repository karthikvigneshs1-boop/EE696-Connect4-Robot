#!/usr/bin/env python3

import rospy
from std_msgs.msg import String  # Example topic type
from sensor_msgs.msg import Image # Image topic type
from cv_bridge import CvBridge, CvBridgeError # For image conversion
import os # For path manipulation

# Import PyQt/PySide modules (choose one based on your installation)
from PyQt5 import QtWidgets, uic, QtGui, QtCore  # PyQt5 example
# from PySide2 import QtWidgets, QtUiTools, QtGui, QtCore # PySide2 example

class MyGUI(QtWidgets.QMainWindow): # Or QWidget if not a main window
    def __init__(self):
        super(MyGUI, self).__init__()

        # Load the UI file
        ui_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ui', 'actual.ui') # Construct path to UI file
        uic.loadUi(ui_file_path, self)

        # Get references to widgets (using object names from Qt Designer)
        # self.image_display_1 = self.findChild(QtWidgets.QLabel, 'image_display_1')
        # self.image_display_2 = self.findChild(QtWidgets.QLabel, 'image_display_2')
        # self.topic_label_1 = self.findChild(QtWidgets.QLabel, 'topic_label_1') # Example topic label
        # self.topic_label_2 = self.findChild(QtWidgets.QLabel, 'topic_label_2') # Example topic label
        self.button_action_1 = self.findChild(QtWidgets.QPushButton, 'button_action_1')
        self.button_action_2 = self.findChild(QtWidgets.QPushButton, 'button_action_2')

        # Connect button signals to slots (functions) - Placeholder functions for now
        self.button_action_1.clicked.connect(self.on_button_action_1_clicked)
        self.button_action_2.clicked.connect(self.on_button_action_2_clicked)

        # ROS setup
        rospy.init_node('my_gui_node', anonymous=True)
        self.bridge = CvBridge() # Initialize CvBridge

        # Example Subscribers (replace with your actual topics and message types)
        # self.topic_subscriber_1 = rospy.Subscriber("topic_1", String, self.topic_callback_1)
        # self.topic_subscriber_2 = rospy.Subscriber("topic_2", String, self.topic_callback_2)
        # self.image_subscriber_1 = rospy.Subscriber("/usb_cam/image_raw", Image, self.image_callback_1)
        # self.image_subscriber_2 = rospy.Subscriber("/usb_cam/image_raw", Image, self.image_callback_2)

        # Initialize topic labels with placeholder text
        # self.topic_label_1.setText("Topic 1 Data: Waiting for messages...")
        # self.topic_label_2.setText("Topic 2 Data: Waiting for messages...")
        # self.image_display_1.setText("Waiting for Image 1...") # Placeholder text for image displays
        # self.image_display_2.setText("Waiting for Image 2...") # Placeholder text for image displays
        # self.image_display_1.setAlignment(QtCore.Qt.AlignCenter) # Center text
        # self.image_display_2.setAlignment(QtCore.Qt.AlignCenter) # Center text

        # self.image_display_1.setMinimumSize(1, 1) # Very small minimum size
        # self.image_display_2.setMinimumSize(1, 1) # Very small minimum size


    def topic_callback_1(self, msg):
        # Process topic message 1 and update GUI
        self.topic_label_1.setText(f"Topic 1 Data: {msg.data}") # Display topic data

    def topic_callback_2(self, msg):
        # Process topic message 2 and update GUI
        self.topic_label_2.setText(f"Topic 2 Data: {msg.data}") # Display topic data

    def image_callback_1(self, msg):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8") # Or "rgb8", "mono8", etc. - adjust encoding if needed
        except CvBridgeError as e:
            print(e)
            return

        # Convert OpenCV image to QImage
        height, width, channels = cv_image.shape
        bytesPerLine = channels * width
        qImg = QtGui.QImage(cv_image.data, width, height, bytesPerLine, QtGui.QImage.Format_RGB888).rgbSwapped() # Or Format_RGB888, Format_Grayscale8 etc. - adjust format if needed

        pixmap = QtGui.QPixmap.fromImage(qImg)
        pixmap = pixmap.scaled(self.image_display_1.width(), self.image_display_1.height(), QtCore.Qt.AspectRatioMode.KeepAspectRatio) # Scale to label size (optional)
        self.image_display_1.setPixmap(pixmap)
        self.image_display_1.setAlignment(QtCore.Qt.AlignCenter) # Keep centered

    def image_callback_2(self, msg):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8") # Or "rgb8", "mono8", etc. - adjust encoding if needed
        except CvBridgeError as e:
            print(e)
            return

        # Convert OpenCV image to QImage
        height, width, channels = cv_image.shape
        bytesPerLine = channels * width
        qImg = QtGui.QImage(cv_image.data, width, height, bytesPerLine, QtGui.QImage.Format_RGB888).rgbSwapped() # Or Format_RGB888, Format_Grayscale8 etc. - adjust format if needed

        pixmap = QtGui.QPixmap.fromImage(qImg)
        pixmap = pixmap.scaled(self.image_display_2.width(), self.image_display_2.height(), QtCore.Qt.AspectRatioMode.KeepAspectRatio) # Scale to label size (optional)
        self.image_display_2.setPixmap(pixmap)
        self.image_display_2.setAlignment(QtCore.Qt.AlignCenter) # Keep centered

    def on_button_action_1_clicked(self):
        print("Button 1 Clicked")

    def on_button_action_2_clicked(self):
        print("Button 2 Clicked")

    def closeEvent(self, event):
        rospy.loginfo("GUI window closed, shutting down ROS node...")
        rospy.signal_shutdown("GUI closed") # Signal ROS shutdown
        event.accept() # Accept the close event (window will close)
        # event.ignore() # If you wanted to prevent closing (for some reason)

if __name__ == '__main__':
    try:
        app = QtWidgets.QApplication([]) # Create PyQt Application
        gui = MyGUI()
        gui.show()
        app.exec_() # Run the application event loop
    except rospy.ROSInterruptException:
        pass