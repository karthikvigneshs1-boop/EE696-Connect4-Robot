import rospy
import tf2_ros
import geometry_msgs.msg

def visualize_pose(pose, frame_id, child_frame_id, duration=0.1):
    """
    Publishes a TF transform to visualize a pose in RViz.

    Args:
        pose (geometry_msgs.msg.Pose): The pose to visualize.
        frame_id (str): The name of the parent frame for the transform.
        child_frame_id (str): The name of the child frame (will be created in RViz).
        duration (float): How long to broadcast the transform in seconds.
    """

    br = tf2_ros.TransformBroadcaster()
    t = geometry_msgs.msg.TransformStamped()

    t.header.stamp = rospy.Time.now()
    t.header.frame_id = frame_id  # The frame the pose is relative to (e.g., "world", "base_link")
    t.child_frame_id = child_frame_id  # A new frame name for the pose (e.g., "desired_pose")

    t.transform.translation.x = pose.position.x
    t.transform.translation.y = pose.position.y
    t.transform.translation.z = pose.position.z

    t.transform.rotation.x = pose.orientation.x
    t.transform.rotation.y = pose.orientation.y
    t.transform.rotation.z = pose.orientation.z
    t.transform.rotation.w = pose.orientation.w

    br.sendTransform(t)
    rospy.sleep(duration)  # Keep broadcasting for a short time.  Remove if you want it persistent

if __name__ == '__main__':
    rospy.init_node('pose_visualizer')

    # Example usage:
    desired_pose = geometry_msgs.msg.Pose()
    desired_pose.position.x = 1.0
    desired_pose.position.y = 0.5
    desired_pose.position.z = 0.7
    # Make sure the following is a valid quaternion!!!
    desired_pose.orientation.x = 0.0
    desired_pose.orientation.y = 0.0
    desired_pose.orientation.z = 0.0
    desired_pose.orientation.w = 1.0 # Identity quaternion

    frame_id = "world"  # Or "world", "map", etc. - whatever your base frame is
    child_frame_id = "desired_pose" # A unique name for the pose you're visualizing.

    try:
        while not rospy.is_shutdown():
            visualize_pose(desired_pose, frame_id, child_frame_id)
    except rospy.ROSInterruptException:
        pass