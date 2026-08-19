# generated from rosidl_cmake/cmake/rosidl_cmake_aggregate_target-extras.cmake.in

# Create a convenience aggregate target ros_c4msgs::ros_c4msgs
# that links all generated interface targets, so downstream packages can use
# a single modern CMake target name instead of ${ros_c4msgs_TARGETS}.
if(ros_c4msgs_TARGETS AND NOT TARGET ros_c4msgs::ros_c4msgs)
  add_library(ros_c4msgs::ros_c4msgs INTERFACE IMPORTED)
  set_target_properties(ros_c4msgs::ros_c4msgs PROPERTIES
    INTERFACE_LINK_LIBRARIES "${ros_c4msgs_TARGETS}")
endif()
