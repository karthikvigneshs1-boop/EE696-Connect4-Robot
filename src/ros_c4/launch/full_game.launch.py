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
                'pixel_format': 'mjpeg2rgb',
                'framerate': 30.0,
                'camera_frame_id': 'usb_cam',
                'io_method': 'mmap'
            }],
            output='screen'
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(get_package_share_directory('realsense2_camera'), 'launch', 'rs_launch.py')
            ),
            launch_arguments={
                'enable_color': 'true',
                'rgb_camera.profile': '640x480x30',
                'enable_depth': 'false',
                'enable_infra1': 'false',
                'enable_infra2': 'false',
                'pointcloud.enable': 'false'
            }.items()
        ),
        Node(
            package='ros_c4arm',
            executable='open_manipulator_driver.py',
            name='open_manipulator_driver',
            output='screen'
        ),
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
