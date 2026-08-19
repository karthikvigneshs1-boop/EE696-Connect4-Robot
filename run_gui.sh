#!/bin/bash
cd /home/master26/ros_work
source /opt/ros/humble/setup.bash
source /home/master26/ros_work/install/setup.bash

C4_WORKSPACE="/home/master26/ros_work/install"

# Support both merged and isolated colcon build layouts
export AMENT_PREFIX_PATH="${C4_WORKSPACE}:${C4_WORKSPACE}/ros_c4:${C4_WORKSPACE}/ros_c4arm:${C4_WORKSPACE}/ros_c4cv:${C4_WORKSPACE}/ros_c4gameplay:${C4_WORKSPACE}/ros_c4msgs:${C4_WORKSPACE}/c4_gui_pkg:${AMENT_PREFIX_PATH}"

export PYTHONPATH="${C4_WORKSPACE}/local/lib/python3.10/dist-packages:${C4_WORKSPACE}/ros_c4msgs/local/lib/python3.10/dist-packages:${C4_WORKSPACE}/ros_c4cv/local/lib/python3.10/dist-packages:/opt/ros/humble/local/lib/python3.10/dist-packages:${PYTHONPATH}"

export LD_LIBRARY_PATH="${C4_WORKSPACE}/lib:${C4_WORKSPACE}/ros_c4msgs/lib:${C4_WORKSPACE}/ros_c4msgs/local/lib/python3.10/dist-packages/ros_c4msgs:${C4_WORKSPACE}/local/lib/python3.10/dist-packages/ros_c4msgs:/opt/ros/humble/lib:${LD_LIBRARY_PATH}"

export PATH="${C4_WORKSPACE}/lib/c4_gui_pkg:${C4_WORKSPACE}/c4_gui_pkg/lib/c4_gui_pkg:${PATH}"

ros2 launch c4_gui_pkg gui.launch.py "$@"
