// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from ros_c4msgs:srv/GetCounterLocation.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__STRUCT_H_
#define ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Constant 'RED'.
static const char * const ros_c4msgs__srv__GetCounterLocation_Request__RED = "red";

/// Constant 'YELLOW'.
static const char * const ros_c4msgs__srv__GetCounterLocation_Request__YELLOW = "yellow";

// Include directives for member types
// Member 'colour'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/GetCounterLocation in the package ros_c4msgs.
typedef struct ros_c4msgs__srv__GetCounterLocation_Request
{
  rosidl_runtime_c__String colour;
} ros_c4msgs__srv__GetCounterLocation_Request;

// Struct for a sequence of ros_c4msgs__srv__GetCounterLocation_Request.
typedef struct ros_c4msgs__srv__GetCounterLocation_Request__Sequence
{
  ros_c4msgs__srv__GetCounterLocation_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} ros_c4msgs__srv__GetCounterLocation_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'point'
#include "geometry_msgs/msg/detail/point__struct.h"

/// Struct defined in srv/GetCounterLocation in the package ros_c4msgs.
typedef struct ros_c4msgs__srv__GetCounterLocation_Response
{
  geometry_msgs__msg__Point point;
  bool counter_found;
} ros_c4msgs__srv__GetCounterLocation_Response;

// Struct for a sequence of ros_c4msgs__srv__GetCounterLocation_Response.
typedef struct ros_c4msgs__srv__GetCounterLocation_Response__Sequence
{
  ros_c4msgs__srv__GetCounterLocation_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} ros_c4msgs__srv__GetCounterLocation_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__STRUCT_H_
