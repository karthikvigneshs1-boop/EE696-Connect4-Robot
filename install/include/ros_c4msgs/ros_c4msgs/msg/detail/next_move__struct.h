// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from ros_c4msgs:msg/NextMove.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__STRUCT_H_
#define ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in msg/NextMove in the package ros_c4msgs.
typedef struct ros_c4msgs__msg__NextMove
{
  uint8_t next_move;
} ros_c4msgs__msg__NextMove;

// Struct for a sequence of ros_c4msgs__msg__NextMove.
typedef struct ros_c4msgs__msg__NextMove__Sequence
{
  ros_c4msgs__msg__NextMove * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} ros_c4msgs__msg__NextMove__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__STRUCT_H_
