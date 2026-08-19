from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='c4_gui_pkg',
            executable='test_double.py',
            name='gui',
            output='screen'
        )
    ])
