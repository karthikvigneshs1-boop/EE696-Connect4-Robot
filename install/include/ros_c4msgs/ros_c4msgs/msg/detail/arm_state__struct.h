// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from ros_c4msgs:msg/ArmState.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__ARM_STATE__STRUCT_H_
#define ROS_C4MSGS__MSG__DETAIL__ARM_STATE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Constant 'ACTIVE'.
static const char * const ros_c4msgs__msg__ArmState__ACTIVE = "ACTIVE";

/// Constant 'IDLE'.
static const char * const ros_c4msgs__msg__ArmState__IDLE = "IDLE";

// Include directives for member types
// Member 'status'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/ArmState in the package ros_c4msgs.
typedef struct ros_c4msgs__msg__ArmState
{
  rosidl_runtime_c__String status;
} ros_c4msgs__msg__ArmState;

// Struct for a sequence of ros_c4msgs__msg__ArmState.
typedef struct ros_c4msgs__msg__ArmState__Sequence
{
  ros_c4msgs__msg__ArmState * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} ros_c4msgs__msg__ArmState__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROS_C4MSGS__MSG__DETAIL__ARM_STATE__STRUCT_H_
