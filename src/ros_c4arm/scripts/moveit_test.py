#!/usr/bin/env python3

import sys
import copy
import rospy
import moveit_commander
import moveit_msgs.msg
import geometry_msgs.msg
from math import pi
from std_msgs.msg import String
from moveit_commander.conversions import pose_to_list

def all_close(goal, actual, tolerance):
  """
  Convenience method for testing if a list of values are within a tolerance of their counterparts in another list
  @param: goal       A list of floats, a Pose or a PoseStamped
  @param: actual     A list of floats, a Pose or a PoseStamped
  @param: tolerance  A float
  @returns: bool
  """
  if type(goal) is list:
    for index in range(len(goal)):
      if abs(actual[index] - goal[index]) > tolerance:
        return False

  elif type(goal) is geometry_msgs.msg.PoseStamped:
    return all_close(goal.pose, actual.pose, tolerance)

  elif type(goal) is geometry_msgs.msg.Pose:
    # Ensure pose_to_list works correctly for comparison
    goal_list = pose_to_list(goal)
    actual_list = pose_to_list(actual)
    # Check position and orientation separately if needed, or combined list
    # This simple check compares the flattened list representation
    if len(goal_list) != len(actual_list):
        rospy.logerr("Pose list lengths differ! Goal: {}, Actual: {}".format(len(goal_list), len(actual_list)))
        return False
    for index in range(len(goal_list)):
        if abs(actual_list[index] - goal_list[index]) > tolerance:
            return False
    # Alternative: Check position and orientation components individually
    # position_close = all(abs(a - g) <= tolerance for a, g in zip([actual.position.x, actual.position.y, actual.position.z],
    #                                                              [goal.position.x, goal.position.y, goal.position.z]))
    # orientation_close = all(abs(a - g) <= tolerance for a, g in zip([actual.orientation.x, actual.orientation.y, actual.orientation.z, actual.orientation.w],
    #                                                                 [goal.orientation.x, goal.orientation.y, goal.orientation.z, goal.orientation.w]))
    # return position_close and orientation_close

  return True


class MoveGroupPythonInterfaceTutorial(object):
  """MoveGroupPythonInterfaceTutorial"""
  def __init__(self):
    super().__init__() # Python 3 super() syntax

    ## BEGIN_SUB_TUTORIAL setup
    ##
    ## First initialize `moveit_commander`_ and a `rospy`_ node:
    moveit_commander.roscpp_initialize(sys.argv)
    rospy.init_node('move_group_python_interface_tutorial', anonymous=True)

    ## Instantiate a `RobotCommander`_ object. Provides information such as the robot's
    ## kinematic model and the robot's current joint states
    robot = moveit_commander.RobotCommander()

    ## Instantiate a `PlanningSceneInterface`_ object. This provides a remote interface
    ## for getting, setting, and updating the robot's internal understanding of the
    ## surrounding world:
    scene = moveit_commander.PlanningSceneInterface()

    ## Instantiate a `MoveGroupCommander`_ object. This object is an interface
    ## to a planning group (group of joints). In this tutorial the group is the primary
    ## arm joints in the Panda robot, so we set the group's name to "panda_arm".
    ## If you are using a different robot, change this value to the name of your robot
    ## arm planning group.
    ## This interface can be used to plan and execute motions:
    # !!! CHANGE "manipulator" to YOUR ROBOT'S PLANNING GROUP NAME !!!
    group_name = "arm" # <--- CHANGE THIS if needed
    move_group = moveit_commander.MoveGroupCommander(group_name)

    ## Create a `DisplayTrajectory`_ ROS publisher which is used to display
    ## trajectories in Rviz:
    display_trajectory_publisher = rospy.Publisher('/move_group/display_planned_path',
                                                   moveit_msgs.msg.DisplayTrajectory,
                                                   queue_size=20)

    ## END_SUB_TUTORIAL

    ## BEGIN_SUB_TUTORIAL basic_info
    ##
    ## Getting Basic Information
    ## ^^^^^^^^^^^^^^^^^^^^^^^^^
    # We can get the name of the reference frame for this robot:
    planning_frame = move_group.get_planning_frame()
    print(f"============ Planning frame: {planning_frame}") # Python 3 print

    # We can also print the name of the end-effector link for this group:
    eef_link = move_group.get_end_effector_link()
    print(f"============ End effector link: {eef_link}") # Python 3 print

    # We can get a list of all the groups in the robot:
    group_names = robot.get_group_names()
    print(f"============ Available Planning Groups: {robot.get_group_names()}") # Python 3 print

    # Sometimes for debugging it is useful to print the entire state of the
    # robot:
    # print("============ Printing robot state")
    # print(robot.get_current_state())
    # print("") # Python 3 print
    ## END_SUB_TUTORIAL

    # Misc variables
    self.box_name = ''
    self.robot = robot
    self.scene = scene
    self.move_group = move_group
    self.display_trajectory_publisher = display_trajectory_publisher
    self.planning_frame = planning_frame
    self.eef_link = eef_link
    self.group_names = group_names


  def go_to_joint_state(self):
    move_group = self.move_group

    ## BEGIN_SUB_TUTORIAL plan_to_joint_state
    ##
    ## Planning to a Joint Goal
    ## ^^^^^^^^^^^^^^^^^^^^^^^^
    joint_goal = move_group.get_current_joint_values()
    print(f"============ Current Joint Values: {joint_goal}") # Python 3 print

    # --- Define the target joint values ---
    # !!! MODIFY these values to match your robot's joint limits and desired configuration !!!
    # Example for a 6-DOF arm (radians)
    # Make sure the number of values matches the number of joints in your planning group
    joint_goal[0] = 0       # Joint 1
    joint_goal[1] = -pi/4   # Joint 2
    joint_goal[2] = pi/4    # Joint 3
    joint_goal[3] = -pi/2   # Joint 4
    # joint_goal[4] = pi/2    # Joint 5
    # joint_goal[5] = pi/3    # Joint 6 (or 0 if 5 DOF)
    # If you have more/less joints, add/remove values here

    rospy.loginfo(f"Planning to joint goal: {joint_goal}")
    move_group.go(joint_goal, wait=True)
    move_group.stop()
    ## END_SUB_TUTORIAL

    current_joints = move_group.get_current_joint_values()
    return all_close(joint_goal, current_joints, 0.01)


  def go_to_pose_goal(self):
    move_group = self.move_group

    ## BEGIN_SUB_TUTORIAL plan_to_pose
    ##
    ## Planning to a Pose Goal
    ## ^^^^^^^^^^^^^^^^^^^^^^^
    pose_goal = geometry_msgs.msg.Pose()

    # --- Define the target pose ---
    # !!! MODIFY these values for your desired end-effector position and orientation !!!
    # Position (meters) - Relative to the planning frame (e.g., 'base_link')
    pose_goal.position.x = 0.167
    pose_goal.position.y = 0.193
    pose_goal.position.z = -0.081

    # Orientation (quaternion: x, y, z, w) - Describes the rotation
    pose_goal.orientation.x = 0.0
    pose_goal.orientation.y = 0.0 # Example: 90 deg rotation around Y
    pose_goal.orientation.z = 0.0
    pose_goal.orientation.w = 0.0 # Example: 90 deg rotation around Y

    rospy.loginfo(f"Planning to pose goal: {pose_goal}")
    move_group.set_pose_target(pose_goal)
    plan = move_group.go(wait=True)
    move_group.stop()
    move_group.clear_pose_targets()
    ## END_SUB_TUTORIAL

    current_pose = self.move_group.get_current_pose().pose
    return all_close(pose_goal, current_pose, 0.01)

  def go_to_named_target(self, target_name):
    move_group = self.move_group
    rospy.loginfo(f"Going to named target: {target_name}")

    move_group.set_named_target(target_name)
    success = move_group.go(wait=True)
    move_group.stop()
    move_group.clear_pose_targets() # Good practice

    if success:
        rospy.loginfo(f"Successfully reached named target: {target_name}")
    else:
        rospy.logwarn(f"Failed to reach named target: {target_name}")

    return success

def main():
  try:
    print("----------------------------------------------------------") # Python 3 print
    print("         MoveIt Simple Controller Demo (Python 3)")       # Python 3 print
    print("----------------------------------------------------------") # Python 3 print
    print("Press Ctrl-C to exit")                                  # Python 3 print
    print() # Python 3 print

    tutorial = MoveGroupPythonInterfaceTutorial()

    # --- Go to a predefined "home" or "ready" position (if defined in SRDF) ---
    # !!! CHANGE "home" to a valid named target for your robot (check your SRDF file) !!!
    home_target_name = "home" # <--- CHANGE THIS if needed
    print(f"============ Press `Enter` to go to the '{home_target_name}' position ...") # Python 3 print
    input() # Python 3 input
    tutorial.go_to_named_target(home_target_name)
    rospy.sleep(1) # Short pause

    # --- Go to a specific Joint Configuration ---
    print("============ Press `Enter` to go to a specific joint state ...") # Python 3 print
    input() # Python 3 input
    tutorial.go_to_joint_state()
    rospy.sleep(1) # Short pause

    # --- Go to a specific Pose Goal ---
    print("============ Press `Enter` to go to a specific pose goal ...") # Python 3 print
    input() # Python 3 input
    tutorial.go_to_pose_goal()
    rospy.sleep(1) # Short pause

    # --- Go back to the "home" position ---
    print(f"============ Press `Enter` to return to the '{home_target_name}' position ...") # Python 3 print
    input() # Python 3 input
    tutorial.go_to_named_target(home_target_name)

    print("============ Demo Complete!") # Python 3 print

  except rospy.ROSInterruptException:
    rospy.loginfo("ROSInterruptException caught. Exiting.")
    return
  except KeyboardInterrupt:
    rospy.loginfo("KeyboardInterrupt caught. Exiting.")
    return
  finally:
    # Ensure MoveIt Commander is shut down cleanly after execution or error
    # Note: rospy.is_shutdown() check might be useful if shutdown happens before finally
    if not rospy.is_shutdown():
        rospy.loginfo("Shutting down MoveIt commander...")
        moveit_commander.roscpp_shutdown()
    rospy.loginfo("Exiting script.")
    # os._exit might still be needed in some complex shutdown scenarios,
    # but let's try without it first for cleaner exit.
    # moveit_commander.os._exit(0) # Uncomment if necessary

if __name__ == '__main__':
  main()
