cmake_minimum_required(VERSION 3.8)
project(ros_c4gameplay)

find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)
find_package(rclpy REQUIRED)
find_package(std_msgs REQUIRED)
find_package(ros_c4msgs REQUIRED)

install(PROGRAMS
  scripts/next_move.py
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
