import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    pkg_share = get_package_share_directory('ros_c4cv')
    default_weights = os.path.join(pkg_share, 'weights', 'april16.pt')

    return LaunchDescription([
        Node(
            package='ros_c4cv',
            executable='test_yolo.py',
            name='test_yolo',
            output='screen',
            parameters=[{
                'weights': default_weights,
                'confidence_threshold': 0.25,
                'camera_topic': '/usb_cam/image_raw',
                'board_state_topic': '/c4/board_state',
            }]
        )
    ])
