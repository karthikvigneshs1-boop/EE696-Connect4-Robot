// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from ros_c4msgs:msg/BoardState.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__BOARD_STATE__STRUCT_H_
#define ROS_C4MSGS__MSG__DETAIL__BOARD_STATE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in msg/BoardState in the package ros_c4msgs.
typedef struct ros_c4msgs__msg__BoardState
{
  uint64_t player1;
  uint64_t player2;
  uint8_t heights[7];
} ros_c4msgs__msg__BoardState;

// Struct for a sequence of ros_c4msgs__msg__BoardState.
typedef struct ros_c4msgs__msg__BoardState__Sequence
{
  ros_c4msgs__msg__BoardState * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} ros_c4msgs__msg__BoardState__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROS_C4MSGS__MSG__DETAIL__BOARD_STATE__STRUCT_H_
