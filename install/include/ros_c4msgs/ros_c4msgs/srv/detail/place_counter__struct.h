// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from ros_c4msgs:srv/PlaceCounter.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__SRV__DETAIL__PLACE_COUNTER__STRUCT_H_
#define ROS_C4MSGS__SRV__DETAIL__PLACE_COUNTER__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'next_move'
#include "ros_c4msgs/msg/detail/next_move__struct.h"

/// Struct defined in srv/PlaceCounter in the package ros_c4msgs.
typedef struct ros_c4msgs__srv__PlaceCounter_Request
{
  ros_c4msgs__msg__NextMove next_move;
} ros_c4msgs__srv__PlaceCounter_Request;

// Struct for a sequence of ros_c4msgs__srv__PlaceCounter_Request.
typedef struct ros_c4msgs__srv__PlaceCounter_Request__Sequence
{
  ros_c4msgs__srv__PlaceCounter_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} ros_c4msgs__srv__PlaceCounter_Request__Sequence;


// Constants defined in the message

/// Struct defined in srv/PlaceCounter in the package ros_c4msgs.
typedef struct ros_c4msgs__srv__PlaceCounter_Response
{
  bool success;
} ros_c4msgs__srv__PlaceCounter_Response;

// Struct for a sequence of ros_c4msgs__srv__PlaceCounter_Response.
typedef struct ros_c4msgs__srv__PlaceCounter_Response__Sequence
{
  ros_c4msgs__srv__PlaceCounter_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} ros_c4msgs__srv__PlaceCounter_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROS_C4MSGS__SRV__DETAIL__PLACE_COUNTER__STRUCT_H_
