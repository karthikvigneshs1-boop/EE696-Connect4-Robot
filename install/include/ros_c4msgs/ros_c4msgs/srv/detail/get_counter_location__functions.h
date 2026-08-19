// generated from rosidl_generator_c/resource/idl__functions.h.em
// with input from ros_c4msgs:srv/GetCounterLocation.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__FUNCTIONS_H_
#define ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__FUNCTIONS_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stdlib.h>

#include "rosidl_runtime_c/visibility_control.h"
#include "ros_c4msgs/msg/rosidl_generator_c__visibility_control.h"

#include "ros_c4msgs/srv/detail/get_counter_location__struct.h"

/// Initialize srv/GetCounterLocation message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * ros_c4msgs__srv__GetCounterLocation_Request
 * )) before or use
 * ros_c4msgs__srv__GetCounterLocation_Request__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__srv__GetCounterLocation_Request__init(ros_c4msgs__srv__GetCounterLocation_Request * msg);

/// Finalize srv/GetCounterLocation message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
void
ros_c4msgs__srv__GetCounterLocation_Request__fini(ros_c4msgs__srv__GetCounterLocation_Request * msg);

/// Create srv/GetCounterLocation message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * ros_c4msgs__srv__GetCounterLocation_Request__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
ros_c4msgs__srv__GetCounterLocation_Request *
ros_c4msgs__srv__GetCounterLocation_Request__create();

/// Destroy srv/GetCounterLocation message.
/**
 * It calls
 * ros_c4msgs__srv__GetCounterLocation_Request__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
void
ros_c4msgs__srv__GetCounterLocation_Request__destroy(ros_c4msgs__srv__GetCounterLocation_Request * msg);

/// Check for srv/GetCounterLocation message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__srv__GetCounterLocation_Request__are_equal(const ros_c4msgs__srv__GetCounterLocation_Request * lhs, const ros_c4msgs__srv__GetCounterLocation_Request * rhs);

/// Copy a srv/GetCounterLocation message.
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
ros_c4msgs__srv__GetCounterLocation_Request__copy(
  const ros_c4msgs__srv__GetCounterLocation_Request * input,
  ros_c4msgs__srv__GetCounterLocation_Request * output);

/// Initialize array of srv/GetCounterLocation messages.
/**
 * It allocates the memory for the number of elements and calls
 * ros_c4msgs__srv__GetCounterLocation_Request__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__srv__GetCounterLocation_Request__Sequence__init(ros_c4msgs__srv__GetCounterLocation_Request__Sequence * array, size_t size);

/// Finalize array of srv/GetCounterLocation messages.
/**
 * It calls
 * ros_c4msgs__srv__GetCounterLocation_Request__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
void
ros_c4msgs__srv__GetCounterLocation_Request__Sequence__fini(ros_c4msgs__srv__GetCounterLocation_Request__Sequence * array);

/// Create array of srv/GetCounterLocation messages.
/**
 * It allocates the memory for the array and calls
 * ros_c4msgs__srv__GetCounterLocation_Request__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
ros_c4msgs__srv__GetCounterLocation_Request__Sequence *
ros_c4msgs__srv__GetCounterLocation_Request__Sequence__create(size_t size);

/// Destroy array of srv/GetCounterLocation messages.
/**
 * It calls
 * ros_c4msgs__srv__GetCounterLocation_Request__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
void
ros_c4msgs__srv__GetCounterLocation_Request__Sequence__destroy(ros_c4msgs__srv__GetCounterLocation_Request__Sequence * array);

/// Check for srv/GetCounterLocation message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__srv__GetCounterLocation_Request__Sequence__are_equal(const ros_c4msgs__srv__GetCounterLocation_Request__Sequence * lhs, const ros_c4msgs__srv__GetCounterLocation_Request__Sequence * rhs);

/// Copy an array of srv/GetCounterLocation messages.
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
ros_c4msgs__srv__GetCounterLocation_Request__Sequence__copy(
  const ros_c4msgs__srv__GetCounterLocation_Request__Sequence * input,
  ros_c4msgs__srv__GetCounterLocation_Request__Sequence * output);

/// Initialize srv/GetCounterLocation message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * ros_c4msgs__srv__GetCounterLocation_Response
 * )) before or use
 * ros_c4msgs__srv__GetCounterLocation_Response__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__srv__GetCounterLocation_Response__init(ros_c4msgs__srv__GetCounterLocation_Response * msg);

/// Finalize srv/GetCounterLocation message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
void
ros_c4msgs__srv__GetCounterLocation_Response__fini(ros_c4msgs__srv__GetCounterLocation_Response * msg);

/// Create srv/GetCounterLocation message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * ros_c4msgs__srv__GetCounterLocation_Response__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
ros_c4msgs__srv__GetCounterLocation_Response *
ros_c4msgs__srv__GetCounterLocation_Response__create();

/// Destroy srv/GetCounterLocation message.
/**
 * It calls
 * ros_c4msgs__srv__GetCounterLocation_Response__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
void
ros_c4msgs__srv__GetCounterLocation_Response__destroy(ros_c4msgs__srv__GetCounterLocation_Response * msg);

/// Check for srv/GetCounterLocation message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__srv__GetCounterLocation_Response__are_equal(const ros_c4msgs__srv__GetCounterLocation_Response * lhs, const ros_c4msgs__srv__GetCounterLocation_Response * rhs);

/// Copy a srv/GetCounterLocation message.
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
ros_c4msgs__srv__GetCounterLocation_Response__copy(
  const ros_c4msgs__srv__GetCounterLocation_Response * input,
  ros_c4msgs__srv__GetCounterLocation_Response * output);

/// Initialize array of srv/GetCounterLocation messages.
/**
 * It allocates the memory for the number of elements and calls
 * ros_c4msgs__srv__GetCounterLocation_Response__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__srv__GetCounterLocation_Response__Sequence__init(ros_c4msgs__srv__GetCounterLocation_Response__Sequence * array, size_t size);

/// Finalize array of srv/GetCounterLocation messages.
/**
 * It calls
 * ros_c4msgs__srv__GetCounterLocation_Response__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
void
ros_c4msgs__srv__GetCounterLocation_Response__Sequence__fini(ros_c4msgs__srv__GetCounterLocation_Response__Sequence * array);

/// Create array of srv/GetCounterLocation messages.
/**
 * It allocates the memory for the array and calls
 * ros_c4msgs__srv__GetCounterLocation_Response__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
ros_c4msgs__srv__GetCounterLocation_Response__Sequence *
ros_c4msgs__srv__GetCounterLocation_Response__Sequence__create(size_t size);

/// Destroy array of srv/GetCounterLocation messages.
/**
 * It calls
 * ros_c4msgs__srv__GetCounterLocation_Response__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
void
ros_c4msgs__srv__GetCounterLocation_Response__Sequence__destroy(ros_c4msgs__srv__GetCounterLocation_Response__Sequence * array);

/// Check for srv/GetCounterLocation message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_ros_c4msgs
bool
ros_c4msgs__srv__GetCounterLocation_Response__Sequence__are_equal(const ros_c4msgs__srv__GetCounterLocation_Response__Sequence * lhs, const ros_c4msgs__srv__GetCounterLocation_Response__Sequence * rhs);

/// Copy an array of srv/GetCounterLocation messages.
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
ros_c4msgs__srv__GetCounterLocation_Response__Sequence__copy(
  const ros_c4msgs__srv__GetCounterLocation_Response__Sequence * input,
  ros_c4msgs__srv__GetCounterLocation_Response__Sequence * output);

#ifdef __cplusplus
}
#endif

#endif  // ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__FUNCTIONS_H_
