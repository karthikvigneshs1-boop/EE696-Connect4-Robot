// generated from rosidl_generator_c/resource/idl__functions.h.em
// with input from ros_c4msgs:msg/NextMove.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__FUNCTIONS_H_
#define ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__FUNCTIONS_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stdlib.h>

#include "rosidl_runtime_c/visibility_control.h"
#include "ros_c4msgs/msg/rosidl_generator_c__visibility_control.h"

#include "ros_c4msgs/msg/detail/next_move__struct.h"

/// Initialize msg/NextMove message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * ros_c4msgs__msg__NextMove
 * )) before or use
 * ros_c4msgs__msg__NextMove__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__msg__NextMove__init(ros_c4msgs__msg__NextMove * msg);

/// Finalize msg/NextMove message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
void
ros_c4msgs__msg__NextMove__fini(ros_c4msgs__msg__NextMove * msg);

/// Create msg/NextMove message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * ros_c4msgs__msg__NextMove__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
ros_c4msgs__msg__NextMove *
ros_c4msgs__msg__NextMove__create();

/// Destroy msg/NextMove message.
/**
 * It calls
 * ros_c4msgs__msg__NextMove__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
void
ros_c4msgs__msg__NextMove__destroy(ros_c4msgs__msg__NextMove * msg);

/// Check for msg/NextMove message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__msg__NextMove__are_equal(const ros_c4msgs__msg__NextMove * lhs, const ros_c4msgs__msg__NextMove * rhs);

/// Copy a msg/NextMove message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__msg__NextMove__copy(
  const ros_c4msgs__msg__NextMove * input,
  ros_c4msgs__msg__NextMove * output);

/// Initialize array of msg/NextMove messages.
/**
 * It allocates the memory for the number of elements and calls
 * ros_c4msgs__msg__NextMove__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__msg__NextMove__Sequence__init(ros_c4msgs__msg__NextMove__Sequence * array, size_t size);

/// Finalize array of msg/NextMove messages.
/**
 * It calls
 * ros_c4msgs__msg__NextMove__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
void
ros_c4msgs__msg__NextMove__Sequence__fini(ros_c4msgs__msg__NextMove__Sequence * array);

/// Create array of msg/NextMove messages.
/**
 * It allocates the memory for the array and calls
 * ros_c4msgs__msg__NextMove__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
ros_c4msgs__msg__NextMove__Sequence *
ros_c4msgs__msg__NextMove__Sequence__create(size_t size);

/// Destroy array of msg/NextMove messages.
/**
 * It calls
 * ros_c4msgs__msg__NextMove__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
void
ros_c4msgs__msg__NextMove__Sequence__destroy(ros_c4msgs__msg__NextMove__Sequence * array);

/// Check for msg/NextMove message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__msg__NextMove__Sequence__are_equal(const ros_c4msgs__msg__NextMove__Sequence * lhs, const ros_c4msgs__msg__NextMove__Sequence * rhs);

/// Copy an array of msg/NextMove messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__msg__NextMove__Sequence__copy(
  const ros_c4msgs__msg__NextMove__Sequence * input,
  ros_c4msgs__msg__NextMove__Sequence * output);

#ifdef __cplusplus
}
#endif

#endif  // ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__FUNCTIONS_H_
