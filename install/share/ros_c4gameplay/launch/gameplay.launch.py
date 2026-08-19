from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='ros_c4gameplay',
            executable='next_move.py',
            name='next_move',
            output='screen'
        )
    ])
