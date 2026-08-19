// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from ros_c4msgs:msg/MoveMade.idl
// generated code does not contain a copyright notice
#include "ros_c4msgs/msg/detail/move_made__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `move_made`
#include "rosidl_runtime_c/string_functions.h"
// Member `board_state`
#include "ros_c4msgs/msg/detail/board_state__functions.h"

bool
ros_c4msgs__msg__MoveMade__init(ros_c4msgs__msg__MoveMade * msg)
{
  if (!msg) {
    return false;
  }
  // move_made
  if (!rosidl_runtime_c__String__init(&msg->move_made)) {
    ros_c4msgs__msg__MoveMade__fini(msg);
    return false;
  }
  // board_state
  if (!ros_c4msgs__msg__BoardState__init(&msg->board_state)) {
    ros_c4msgs__msg__MoveMade__fini(msg);
    return false;
  }
  return true;
}

void
ros_c4msgs__msg__MoveMade__fini(ros_c4msgs__msg__MoveMade * msg)
{
  if (!msg) {
    return;
  }
  // move_made
  rosidl_runtime_c__String__fini(&msg->move_made);
  // board_state
  ros_c4msgs__msg__BoardState__fini(&msg->board_state);
}

bool
ros_c4msgs__msg__MoveMade__are_equal(const ros_c4msgs__msg__MoveMade * lhs, const ros_c4msgs__msg__MoveMade * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // move_made
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->move_made), &(rhs->move_made)))
  {
    return false;
  }
  // board_state
  if (!ros_c4msgs__msg__BoardState__are_equal(
      &(lhs->board_state), &(rhs->board_state)))
  {
    return false;
  }
  return true;
}

bool
ros_c4msgs__msg__MoveMade__copy(
  const ros_c4msgs__msg__MoveMade * input,
  ros_c4msgs__msg__MoveMade * output)
{
  if (!input || !output) {
    return false;
  }
  // move_made
  if (!rosidl_runtime_c__String__copy(
      &(input->move_made), &(output->move_made)))
  {
    return false;
  }
  // board_state
  if (!ros_c4msgs__msg__BoardState__copy(
      &(input->board_state), &(output->board_state)))
  {
    return false;
  }
  return true;
}

ros_c4msgs__msg__MoveMade *
ros_c4msgs__msg__MoveMade__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__msg__MoveMade * msg = (ros_c4msgs__msg__MoveMade *)allocator.allocate(sizeof(ros_c4msgs__msg__MoveMade), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(ros_c4msgs__msg__MoveMade));
  bool success = ros_c4msgs__msg__MoveMade__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
ros_c4msgs__msg__MoveMade__destroy(ros_c4msgs__msg__MoveMade * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    ros_c4msgs__msg__MoveMade__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
ros_c4msgs__msg__MoveMade__Sequence__init(ros_c4msgs__msg__MoveMade__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__msg__MoveMade * data = NULL;

  if (size) {
    data = (ros_c4msgs__msg__MoveMade *)allocator.zero_allocate(size, sizeof(ros_c4msgs__msg__MoveMade), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = ros_c4msgs__msg__MoveMade__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        ros_c4msgs__msg__MoveMade__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
ros_c4msgs__msg__MoveMade__Sequence__fini(ros_c4msgs__msg__MoveMade__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      ros_c4msgs__msg__MoveMade__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

ros_c4msgs__msg__MoveMade__Sequence *
ros_c4msgs__msg__MoveMade__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__msg__MoveMade__Sequence * array = (ros_c4msgs__msg__MoveMade__Sequence *)allocator.allocate(sizeof(ros_c4msgs__msg__MoveMade__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = ros_c4msgs__msg__MoveMade__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
ros_c4msgs__msg__MoveMade__Sequence__destroy(ros_c4msgs__msg__MoveMade__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    ros_c4msgs__msg__MoveMade__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
ros_c4msgs__msg__MoveMade__Sequence__are_equal(const ros_c4msgs__msg__MoveMade__Sequence * lhs, const ros_c4msgs__msg__MoveMade__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!ros_c4msgs__msg__MoveMade__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
ros_c4msgs__msg__MoveMade__Sequence__copy(
  const ros_c4msgs__msg__MoveMade__Sequence * input,
  ros_c4msgs__msg__MoveMade__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(ros_c4msgs__msg__MoveMade);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    ros_c4msgs__msg__MoveMade * data =
      (ros_c4msgs__msg__MoveMade *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!ros_c4msgs__msg__MoveMade__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          ros_c4msgs__msg__MoveMade__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!ros_c4msgs__msg__MoveMade__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
