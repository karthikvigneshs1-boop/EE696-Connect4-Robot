cmake_minimum_required(VERSION 3.8)
project(c4_gui_pkg)

find_package(ament_cmake REQUIRED)
find_package(rclpy REQUIRED)
find_package(cv_bridge REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(std_msgs REQUIRED)
find_package(ros_c4msgs REQUIRED)

install(PROGRAMS
  src/test_double.py
  src/c4_gui_node.py
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY launch ui
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
