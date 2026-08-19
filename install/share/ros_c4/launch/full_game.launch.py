import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='usb_cam',
            executable='usb_cam_node_exe',
            name='usb_cam',
            remappings=[
                ('image_raw', '/usb_cam/image_raw')
            ],
            parameters=[{
                'video_device': '/dev/video6',
                'image_width': 640,
                'image_height': 480,
                'pixel_format': 'yuyv',
                'camera_frame_id': 'usb_cam',
                'io_method': 'mmap'
            }],
            output='screen'
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(get_package_share_directory('realsense2_camera'), 'launch', 'rs_launch.py')
            )
        ),
        Node(
            package='ros_c4arm',
            executable='open_manipulator_driver.py',
            name='open_manipulator_driver',
            output='screen'
        ),
        # place_counter.py is intentionally NOT launched here.
        # open_manipulator_driver.py handles the /c4/place_counter service directly
        # and drives servos itself. Running both caused place_counter.py to intercept
        # the service and send conflicting trajectory commands back to the arm.
        Node(
            package='ros_c4cv',
            executable='test_yolo.py',
            name='test_yolo',
            output='screen'
        ),
        Node(
            package='ros_c4gameplay',
            executable='next_move.py',
            name='next_move',
            output='screen'
        ),
        Node(
            package='ros_c4',
            executable='game_controller.py',
            name='game_controller',
            output='screen'
        ),
    ])
