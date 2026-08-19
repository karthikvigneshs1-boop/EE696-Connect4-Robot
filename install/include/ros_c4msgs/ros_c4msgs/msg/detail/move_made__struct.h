// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from ros_c4msgs:msg/MoveMade.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__MOVE_MADE__STRUCT_H_
#define ROS_C4MSGS__MSG__DETAIL__MOVE_MADE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Constant 'PLAYER1_MOVE'.
static const char * const ros_c4msgs__msg__MoveMade__PLAYER1_MOVE = "PLAYER1_MOVE";

/// Constant 'PLAYER2_MOVE'.
static const char * const ros_c4msgs__msg__MoveMade__PLAYER2_MOVE = "PLAYER2_MOVE";

// Include directives for member types
// Member 'move_made'
#include "rosidl_runtime_c/string.h"
// Member 'board_state'
#include "ros_c4msgs/msg/detail/board_state__struct.h"

/// Struct defined in msg/MoveMade in the package ros_c4msgs.
typedef struct ros_c4msgs__msg__MoveMade
{
  rosidl_runtime_c__String move_made;
  ros_c4msgs__msg__BoardState board_state;
} ros_c4msgs__msg__MoveMade;

// Struct for a sequence of ros_c4msgs__msg__MoveMade.
typedef struct ros_c4msgs__msg__MoveMade__Sequence
{
  ros_c4msgs__msg__MoveMade * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} ros_c4msgs__msg__MoveMade__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROS_C4MSGS__MSG__DETAIL__MOVE_MADE__STRUCT_H_
