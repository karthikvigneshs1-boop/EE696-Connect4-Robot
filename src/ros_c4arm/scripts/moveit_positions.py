#!/usr/bin/env python3

import sys
import geometry_msgs.msg
import moveit_msgs.msg
import rospy
import moveit_commander
import moveit_msgs
import geometry_msgs
from math import pi
import tf2_ros
from tf.transformations import quaternion_from_euler
from math import radians


def main():
    planning_frame = move_group.get_planning_frame()
    print("============ Planning frame: %s" % planning_frame)

    eef_link = move_group.get_end_effector_link()
    print("============ End effector link: %s" % eef_link)

    group_names = robot.get_group_names()
    print("============ Available Planning Groups:", group_names)

    print("============ Printing robot state")
    print(robot.get_current_state())
    print("")

    # joint_goal = move_group.get_current_joint_values()
    # joint_goal[0] = 0
    # joint_goal[1] = 0
    # joint_goal[2] = 0
    # joint_goal[3] = 0
    # move_group.go(joint_goal, wait=True)
    # move_group.stop()
    print("sleeping for 2s")
    rospy.sleep(2)

    pose_goal = geometry_msgs.msg.Pose()
    pose_goal.position.x = 0.184
    pose_goal.position.y = -0.006
    pose_goal.position.z = -0.08

    rotation = [0, 90, 0]
    rotation = [radians(rot) for rot in rotation]

    rotation_q = quaternion_from_euler(rotation[0],rotation[1],rotation[2])
    print(rotation_q)

    pose_goal.orientation.x = rotation_q[0]
    pose_goal.orientation.y = rotation_q[1]
    pose_goal.orientation.z = rotation_q[2]
    pose_goal.orientation.w = rotation_q[3]

    # pose_goal.orientation.x = 1e-6
    # pose_goal.orientation.y = 1e-6
    # pose_goal.orientation.z = 1e-6
    # pose_goal.orientation.w = 1.000000

    move_group.set_goal_tolerance(0.01)    


    move_group.set_pose_target(pose_goal)
    input()

    success = move_group.go(wait=True)
    if success:
        print("Planning successful.")
    else:
        print("Planning failed.")
    move_group.stop()
    move_group.clear_pose_targets()



if __name__ == "__main__":
    moveit_commander.roscpp_initialize(sys.argv)
    rospy.init_node("move_group_test", anonymous=True)

    robot = moveit_commander.RobotCommander()

    scene = moveit_commander.PlanningSceneInterface()

    group_name = "arm"
    move_group = moveit_commander.MoveGroupCommander(group_name)

    display_trajectory_publisher = rospy.Publisher(
        name="/move_group/display_planned_path",
        data_class=moveit_msgs.msg.DisplayTrajectory,
        queue_size=20
    )

    move_group.set_planning_time(10)

    br = tf2_ros.TransformBroadcaster()

    main()
