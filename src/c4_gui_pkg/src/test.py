#!/usr/bin/env python3

import sys
import rospy
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QGroupBox, QRadioButton, QPushButton, QLabel,
                             QSizePolicy)
from PyQt5.QtCore import Qt, pyqtSlot

class GameSettingsGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        # Initialize ROS node after UI setup
        try:
            # Give the node a unique name to allow multiple instances if needed,
            # or keep it fixed if only one instance should run.
            rospy.init_node('game_settings_gui_node', anonymous=True) 
            rospy.loginfo("Game Settings GUI node started.")
        except rospy.ROSInitException as e:
            print(f"Failed to initialize ROS node: {e}")
            # Decide if the GUI should still run without ROS
            # For now, we'll let it continue but ROS features won't work.
            pass

    def init_ui(self):
        self.setWindowTitle('Game Settings')
        self.setGeometry(300, 300, 350, 450) # x, y, width, height

        # Main Layout
        main_layout = QVBoxLayout()

        # --- Game Type ---
        self.group_game_type = QGroupBox("Game Type")
        game_type_layout = QVBoxLayout()
        self.rb_human_vs_robot = QRadioButton("Human vs Robot")
        self.rb_robot_vs_robot = QRadioButton("Robot vs Robot")
        self.rb_human_vs_robot.setChecked(True) # Default selection
        game_type_layout.addWidget(self.rb_human_vs_robot)
        game_type_layout.addWidget(self.rb_robot_vs_robot)
        self.group_game_type.setLayout(game_type_layout)
        main_layout.addWidget(self.group_game_type)

        # --- Counter Colour ---
        self.group_counter_colour = QGroupBox("Counter Colour")
        counter_colour_layout = QVBoxLayout()
        self.rb_human_red = QRadioButton("Human Red / Robot Yellow")
        self.rb_human_yellow = QRadioButton("Human Yellow / Robot Red")
        self.rb_human_red.setChecked(True) # Default selection
        counter_colour_layout.addWidget(self.rb_human_red)
        counter_colour_layout.addWidget(self.rb_human_yellow)
        self.group_counter_colour.setLayout(counter_colour_layout)
        main_layout.addWidget(self.group_counter_colour)

        # --- Robot Difficulty ---
        self.group_difficulty = QGroupBox("Robot Difficulty")
        difficulty_layout = QVBoxLayout()
        self.rb_easy = QRadioButton("Easy")
        self.rb_hard = QRadioButton("Hard")
        self.rb_impossible = QRadioButton("Impossible")
        self.rb_easy.setChecked(True) # Default selection
        difficulty_layout.addWidget(self.rb_easy)
        difficulty_layout.addWidget(self.rb_hard)
        difficulty_layout.addWidget(self.rb_impossible)
        self.group_difficulty.setLayout(difficulty_layout)
        main_layout.addWidget(self.group_difficulty)

        # --- First to Move ---
        self.group_first_move = QGroupBox("First to Move")
        first_move_layout = QVBoxLayout()
        self.rb_first_human = QRadioButton("Human")
        self.rb_first_robot = QRadioButton("Robot")
        self.rb_first_human.setChecked(True) # Default selection
        first_move_layout.addWidget(self.rb_first_human)
        first_move_layout.addWidget(self.rb_first_robot)
        self.group_first_move.setLayout(first_move_layout)
        main_layout.addWidget(self.group_first_move)
        
        # Add stretch to push buttons to the bottom
        main_layout.addStretch(1)

        # --- Buttons ---
        button_layout = QHBoxLayout()
        self.btn_start = QPushButton("Start")
        self.btn_finish = QPushButton("Finish")
        button_layout.addStretch(1) # Push buttons to the right
        button_layout.addWidget(self.btn_start)
        button_layout.addWidget(self.btn_finish)
        main_layout.addLayout(button_layout)

        # Set Main Layout
        self.setLayout(main_layout)

        # --- Connect Signals and Slots ---
        # Game type changes trigger updates to other sections
        self.rb_human_vs_robot.toggled.connect(self.update_options_state)
        self.rb_robot_vs_robot.toggled.connect(self.update_options_state)

        # Button actions
        self.btn_start.clicked.connect(self.on_start_clicked)
        self.btn_finish.clicked.connect(self.on_finish_clicked)

        # --- Initial State Update ---
        self.update_options_state() # Set initial enabled/disabled states

    @pyqtSlot() # Explicitly mark as a slot
    def update_options_state(self):
        # Check which game type is selected
        is_human_vs_robot = self.rb_human_vs_robot.isChecked()
        is_robot_vs_robot = self.rb_robot_vs_robot.isChecked()

        # Enable/Disable Counter Colour group
        # Only enabled for Human vs Robot
        self.group_counter_colour.setEnabled(is_human_vs_robot)

        # Enable/Disable Robot Difficulty group
        # Enabled if any robot is involved (both modes in this case)
        # This group seems always relevant based on the sketch's options
        self.group_difficulty.setEnabled(is_human_vs_robot or is_robot_vs_robot) 

        # Enable/Disable First to Move group
        # Whole group disabled for Robot vs Robot? Sketch implies choice is Human/Robot
        # Let's assume the *choice* only makes sense in Human vs Robot.
        # If Robot vs Robot, perhaps the first move is random or fixed (handled elsewhere).
        self.group_first_move.setEnabled(is_human_vs_robot)
        
        # Specifically disable the "Human" option within "First to Move" if it's Robot vs Robot
        # Although the group is disabled above, this adds robustness
        self.rb_first_human.setEnabled(is_human_vs_robot)

        # If Robot vs Robot is selected and First Move group becomes disabled,
        # maybe force select "Robot" as the only logical first mover?
        # Or just leave the selection as is, knowing the group is disabled.
        # For simplicity, we just disable the group and the human option.
        # If the group gets re-enabled, the previous selection will persist.
        # If the group is disabled, ensure a default state if re-enabled?
        if not is_human_vs_robot:
             # When switching *away* from Human vs Robot, ensure a safe/default
             # state for potentially re-enabled options if needed.
             # e.g., self.rb_first_robot.setChecked(True) 
             #       (though the group is disabled, so maybe not necessary)
             pass


    @pyqtSlot()
    def on_start_clicked(self):
        # Collect selected options
        config = {}

        # Game Type
        if self.rb_human_vs_robot.isChecked():
            config['game_type'] = 'Human vs Robot'
        else:
            config['game_type'] = 'Robot vs Robot'

        # Counter Colour (only if relevant)
        if self.group_counter_colour.isEnabled():
            if self.rb_human_red.isChecked():
                config['human_colour'] = 'Red'
                config['robot_colour'] = 'Yellow'
            else:
                config['human_colour'] = 'Yellow'
                config['robot_colour'] = 'Red'
        else:
             config['human_colour'] = None # Or some indicator it's not applicable
             config['robot_colour'] = None # Or maybe assign default if RvR? Depends on game logic.


        # Robot Difficulty (always relevant here)
        if self.rb_easy.isChecked():
            config['difficulty'] = 'Easy'
        elif self.rb_hard.isChecked():
            config['difficulty'] = 'Hard'
        else:
            config['difficulty'] = 'Impossible'

        # First to Move (only if relevant)
        if self.group_first_move.isEnabled():
            if self.rb_first_human.isChecked():
                config['first_move'] = 'Human'
            else:
                config['first_move'] = 'Robot'
        else:
            # If Robot vs Robot, who goes first? Define default or indicate N/A
            config['first_move'] = 'Robot' # Assuming Robot always goes first if Human not involved? Or 'Random'?

        # --- Output the configuration ---
        print("--- Game Starting with Configuration ---")
        for key, value in config.items():
            print(f"{key}: {value}")
        print("--------------------------------------")

        # Here you would typically:
        # 1. Publish the config to a ROS topic:
        #    publisher.publish(GameConfigMessage(**config)) # Assuming a custom message
        # 2. Call a ROS service to start the game:
        #    rospy.wait_for_service('start_game')
        #    try:
        #        start_game_service = rospy.ServiceProxy('start_game', StartGameService)
        #        response = start_game_service(config['game_type'], config['difficulty'], ...)
        #        print(f"Game started: {response.success}")
        #    except rospy.ServiceException as e:
        #        print(f"Service call failed: {e}")
        # 3. Maybe disable the settings window or close it.
        # self.setEnabled(False) # Disable further changes after starting

    @pyqtSlot()
    def on_finish_clicked(self):
        rospy.loginfo("Finish button clicked. Shutting down GUI.")
        # Optionally signal ROS shutdown if the node should stop
        # rospy.signal_shutdown("GUI closed by user") 
        QApplication.instance().quit() # Quit the Qt application loop

    def closeEvent(self, event):
        # Ensure ROS node is shutdown cleanly if the window is closed by 'X'
        rospy.loginfo("Window closed. Shutting down GUI node.")
        # rospy.signal_shutdown("GUI window closed") 
        event.accept() # Accept the close event


if __name__ == '__main__':
    try:
        app = QApplication(sys.argv)
        gui = GameSettingsGUI()
        gui.show()
        # Start the Qt event loop. sys.exit ensures a clean exit code.
        # The ROS node runs within this event loop implicitly.
        sys.exit(app.exec_())
    except rospy.ROSInterruptException:
        print("ROS node interrupted before GUI could start.")
    except Exception as e:
        print(f"An error occurred: {e}")
        # Optionally add rospy logging here if the node might have initialized
        # rospy.logerr(f"An error occurred: {e}") 
    finally:
        # This block might not be reached if sys.exit() is called,
        # but good practice for resource cleanup if needed elsewhere.
        pass