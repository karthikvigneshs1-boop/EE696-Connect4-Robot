cmake_minimum_required(VERSION 3.8)
project(ros_c4cv)

find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)
find_package(rclpy REQUIRED)
find_package(cv_bridge REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(std_msgs REQUIRED)
find_package(ros_c4msgs REQUIRED)

install(PROGRAMS
  scripts/test_yolo.py
  scripts/counter_locator.py
  scripts/display_board_state.py
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY launch weights
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
