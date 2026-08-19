cmake_minimum_required(VERSION 3.8)
project(ros_c4arm)

find_package(ament_cmake REQUIRED)
find_package(rclpy REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(std_msgs REQUIRED)
find_package(ros_c4msgs REQUIRED)

install(PROGRAMS
  scripts/open_manipulator_driver.py
  scripts/place_counter.py
  scripts/counter_picker.py
  scripts/full_testing_reliability.py
  scripts/pick_testing_reliability.py
  scripts/place_testing_reliability.py
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
