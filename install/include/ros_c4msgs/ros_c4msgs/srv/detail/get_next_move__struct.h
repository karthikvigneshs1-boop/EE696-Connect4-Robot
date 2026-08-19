// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from ros_c4msgs:srv/GetNextMove.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__SRV__DETAIL__GET_NEXT_MOVE__STRUCT_H_
#define ROS_C4MSGS__SRV__DETAIL__GET_NEXT_MOVE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'move_made'
#include "ros_c4msgs/msg/detail/move_made__struct.h"

/// Struct defined in srv/GetNextMove in the package ros_c4msgs.
typedef struct ros_c4msgs__srv__GetNextMove_Request
{
  ros_c4msgs__msg__MoveMade move_made;
} ros_c4msgs__srv__GetNextMove_Request;

// Struct for a sequence of ros_c4msgs__srv__GetNextMove_Request.
typedef struct ros_c4msgs__srv__GetNextMove_Request__Sequence
{
  ros_c4msgs__srv__GetNextMove_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} ros_c4msgs__srv__GetNextMove_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'next_move'
#include "ros_c4msgs/msg/detail/next_move__struct.h"

/// Struct defined in srv/GetNextMove in the package ros_c4msgs.
typedef struct ros_c4msgs__srv__GetNextMove_Response
{
  ros_c4msgs__msg__NextMove next_move;
} ros_c4msgs__srv__GetNextMove_Response;

// Struct for a sequence of ros_c4msgs__srv__GetNextMove_Response.
typedef struct ros_c4msgs__srv__GetNextMove_Response__Sequence
{
  ros_c4msgs__srv__GetNextMove_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} ros_c4msgs__srv__GetNextMove_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROS_C4MSGS__SRV__DETAIL__GET_NEXT_MOVE__STRUCT_H_
