#!/usr/bin/env python3

import rospy
import tf2_ros
import tf2_geometry_msgs # Required for PointStamped transformation
import sensor_msgs.msg
import geometry_msgs.msg
from cv_bridge import CvBridge, CvBridgeError
import numpy as np

class DepthToWorldConverter:
    def __init__(self):
        rospy.init_node('depth_to_world_converter', anonymous=True)

        # --- Configuration ---
        # TODO: Replace with your actual topic names
        self.depth_image_topic = "/camera/aligned_depth_to_color/image_raw"
        self.camera_info_topic = "/camera/aligned_depth_to_color/camera_info" # Use info topic corresponding to depth image
        # TODO: Replace with your actual frame names
        self.target_frame = "world" # Or "world", "map", etc.
        # TODO: Define the pixel you want to query (e.g., center pixel)
        # These might be dynamically set based on some other input in a real application
        self.query_pixel_u = -1 # Placeholder, will be set later
        self.query_pixel_v = -1 # Placeholder

        # --- Internal Variables ---
        self.camera_info = None
        self.camera_intrinsics = {} # Stores K matrix values fx, fy, cx, cy
        self.camera_optical_frame = None
        self.bridge = CvBridge()
        self.tf_buffer = tf2_ros.Buffer(rospy.Duration(10.0)) # Buffer duration (e.g., 10 seconds)
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer)

        # --- Get Camera Info (Wait for the first message) ---
        rospy.loginfo("Waiting for camera info on topic: {}".format(self.camera_info_topic))
        try:
            self.camera_info = rospy.wait_for_message(self.camera_info_topic, sensor_msgs.msg.CameraInfo, timeout=10.0)
            if self.camera_info:
                self.camera_optical_frame = self.camera_info.header.frame_id
                self.camera_intrinsics['fx'] = self.camera_info.K[0]
                self.camera_intrinsics['fy'] = self.camera_info.K[4]
                self.camera_intrinsics['cx'] = self.camera_info.K[2]
                self.camera_intrinsics['cy'] = self.camera_info.K[5]
                # Set query pixel to center if not specified
                if self.query_pixel_u < 0 or self.query_pixel_v < 0:
                   self.query_pixel_u = self.camera_info.width // 2
                   self.query_pixel_v = self.camera_info.height // 2
                rospy.loginfo("Received CameraInfo. Optical frame: '{}'. Intrinsics (fx,fy,cx,cy): ({}, {}, {}, {}). Query pixel: ({}, {})".format(
                    self.camera_optical_frame,
                    self.camera_intrinsics['fx'], self.camera_intrinsics['fy'],
                    self.camera_intrinsics['cx'], self.camera_intrinsics['cy'],
                    self.query_pixel_u, self.query_pixel_v))
            else:
                 rospy.logerr("Failed to receive camera info.")
                 rospy.signal_shutdown("No CameraInfo received.")
                 return

        except rospy.ROSException as e:
            rospy.logerr("Timeout waiting for CameraInfo message: %s", e)
            rospy.signal_shutdown("No CameraInfo received.")
            return
        except KeyError:
             rospy.logerr("CameraInfo message invalid (missing K matrix?): %s", self.camera_info)
             rospy.signal_shutdown("Invalid CameraInfo.")
             return

        # --- Subscribe to Depth Image ---
        self.depth_sub = rospy.Subscriber(self.depth_image_topic, sensor_msgs.msg.Image, self.depth_callback, queue_size=1)
        rospy.loginfo("Subscribed to depth image topic: {}".format(self.depth_image_topic))
        rospy.loginfo("Target frame for output: {}".format(self.target_frame))


    def depth_callback(self, depth_msg):
        if not self.camera_info:
            rospy.logwarn_throttle(5.0, "Waiting for camera info...")
            return

        try:
            # Use cv_bridge() to convert the ROS image message to an OpenCV image (NumPy array)
            # Note: Realsense depth is often '16UC1' (mm) or '32FC1' (meters)
            # Check encoding with: rostopic echo /camera/depth/image_rect_raw/encoding
            # If '16UC1', depth_value below will be in mm. If '32FC1', it's in meters.
            cv_image = self.bridge.imgmsg_to_cv2(depth_msg, desired_encoding='passthrough')
            depth_value = cv_image[self.query_pixel_v, self.query_pixel_u]

            # --- Data Type Handling & Unit Conversion ---
            depth_in_meters = 0.0
            is_valid_depth = False

            if depth_msg.encoding == '16UC1':
                # Raw depth (often mm), ignore 0 values (no return)
                if depth_value > 0:
                    depth_in_meters = float(depth_value) / 1000.0 # Convert mm to meters
                    is_valid_depth = True
            elif depth_msg.encoding == '32FC1':
                # Aligned depth (often meters), ignore NaN or non-positive values
                if np.isfinite(depth_value) and depth_value > 0:
                    depth_in_meters = float(depth_value) # Already in meters
                    is_valid_depth = True
            else:
                rospy.logerr_throttle(5.0, "Unsupported depth encoding: {}".format(depth_msg.encoding))
                return

            if not is_valid_depth:
                rospy.logwarn_throttle(5.0, "Invalid depth value ({}) at pixel ({}, {}). Skipping.".format(
                    depth_value, self.query_pixel_u, self.query_pixel_v))
                return

            # --- Step 1: Convert Pixel + Depth to Camera Frame Point ---
            # Using the pinhole camera model formulas
            cam_x = (self.query_pixel_u - self.camera_intrinsics['cx']) * depth_in_meters / self.camera_intrinsics['fx']
            cam_y = (self.query_pixel_v - self.camera_intrinsics['cy']) * depth_in_meters / self.camera_intrinsics['fy']
            cam_z = depth_in_meters

            # Create a PointStamped message in the camera's optical frame
            point_in_camera_frame = geometry_msgs.msg.PointStamped()
            point_in_camera_frame.header = depth_msg.header # Use timestamp and frame_id from depth image
            # Ensure frame_id matches the one received from CameraInfo (should be the same as depth_msg.header.frame_id)
            if point_in_camera_frame.header.frame_id != self.camera_optical_frame:
                 rospy.logwarn_once("Depth image frame_id '{}' differs from CameraInfo frame_id '{}'. Using depth image frame_id.".format(
                      point_in_camera_frame.header.frame_id, self.camera_optical_frame))
                 # Update the frame expected by TF if needed, though usually they match for corresponding topics
                 # self.camera_optical_frame = point_in_camera_frame.header.frame_id

            point_in_camera_frame.point.x = cam_x
            point_in_camera_frame.point.y = cam_y
            point_in_camera_frame.point.z = cam_z

            # --- Step 2: Transform the point to the target frame using TF ---
            try:
                # Use the time from the depth image header for the lookup
                # lookup_time = depth_msg.header.stamp
                # Or use rospy.Time(0) for the latest available transform
                lookup_time = rospy.Time(0)
                timeout = rospy.Duration(0.1) # Max time to wait for transform

                # Transform the point
                point_in_target_frame = self.tf_buffer.transform(
                    point_in_camera_frame,
                    self.target_frame,
                    timeout=timeout
                )

                # --- Output ---
                rospy.loginfo("Pixel ({}, {}), Depth: {:.3f}m -> Camera Frame ({}): [{:.6f}, {:.6f}, {:.3f}] -> Target Frame ({}): [{:.3f}, {:.3f}, {:.3f}]".format(
                    self.query_pixel_u, self.query_pixel_v, depth_in_meters,
                    point_in_camera_frame.header.frame_id,
                    point_in_camera_frame.point.x, point_in_camera_frame.point.y, point_in_camera_frame.point.z,
                    self.target_frame,
                    point_in_target_frame.point.x, point_in_target_frame.point.y, point_in_target_frame.point.z
                ))

            except (tf2_ros.LookupException, tf2_ros.ConnectivityException, tf2_ros.ExtrapolationException) as e:
                rospy.logwarn_throttle(5.0, "TF transform error from '{}' to '{}': {}".format(
                    point_in_camera_frame.header.frame_id, self.target_frame, e))

        except CvBridgeError as e:
            rospy.logerr("CvBridge Error: {0}".format(e))
        except IndexError:
             rospy.logerr("Pixel indices ({}, {}) out of range for image size ({}, {}).".format(
                  self.query_pixel_u, self.query_pixel_v, cv_image.shape[1], cv_image.shape[0])) # Note OpenCV uses (height, width)
        except Exception as e:
             rospy.logerr("An unexpected error occurred: {}".format(e))


if __name__ == '__main__':
    try:
        converter = DepthToWorldConverter()
        rospy.spin() # Keep the node running until shutdown
    except rospy.ROSInterruptException:
        pass
    except Exception as e:
         rospy.logerr("Unhandled exception in main: {}".format(e))