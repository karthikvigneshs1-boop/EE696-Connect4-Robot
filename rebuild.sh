#!/bin/bash
cd /home/master26/ros_work
source /opt/ros/humble/setup.bash
echo "[Rebuild] Building Connect Four ROS 2 packages with symlink install..."
colcon build --symlink-install --merge-install
echo "[Rebuild] Build complete!"
