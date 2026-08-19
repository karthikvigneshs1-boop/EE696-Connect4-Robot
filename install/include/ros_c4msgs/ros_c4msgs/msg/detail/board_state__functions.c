// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from ros_c4msgs:msg/BoardState.idl
// generated code does not contain a copyright notice
#include "ros_c4msgs/msg/detail/board_state__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


bool
ros_c4msgs__msg__BoardState__init(ros_c4msgs__msg__BoardState * msg)
{
  if (!msg) {
    return false;
  }
  // player1
  // player2
  // heights
  return true;
}

void
ros_c4msgs__msg__BoardState__fini(ros_c4msgs__msg__BoardState * msg)
{
  if (!msg) {
    return;
  }
  // player1
  // player2
  // heights
}

bool
ros_c4msgs__msg__BoardState__are_equal(const ros_c4msgs__msg__BoardState * lhs, const ros_c4msgs__msg__BoardState * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // player1
  if (lhs->player1 != rhs->player1) {
    return false;
  }
  // player2
  if (lhs->player2 != rhs->player2) {
    return false;
  }
  // heights
  for (size_t i = 0; i < 7; ++i) {
    if (lhs->heights[i] != rhs->heights[i]) {
      return false;
    }
  }
  return true;
}

bool
ros_c4msgs__msg__BoardState__copy(
  const ros_c4msgs__msg__BoardState * input,
  ros_c4msgs__msg__BoardState * output)
{
  if (!input || !output) {
    return false;
  }
  // player1
  output->player1 = input->player1;
  // player2
  output->player2 = input->player2;
  // heights
  for (size_t i = 0; i < 7; ++i) {
    output->heights[i] = input->heights[i];
  }
  return true;
}

ros_c4msgs__msg__BoardState *
ros_c4msgs__msg__BoardState__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__msg__BoardState * msg = (ros_c4msgs__msg__BoardState *)allocator.allocate(sizeof(ros_c4msgs__msg__BoardState), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(ros_c4msgs__msg__BoardState));
  bool success = ros_c4msgs__msg__BoardState__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
ros_c4msgs__msg__BoardState__destroy(ros_c4msgs__msg__BoardState * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    ros_c4msgs__msg__BoardState__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
ros_c4msgs__msg__BoardState__Sequence__init(ros_c4msgs__msg__BoardState__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__msg__BoardState * data = NULL;

  if (size) {
    data = (ros_c4msgs__msg__BoardState *)allocator.zero_allocate(size, sizeof(ros_c4msgs__msg__BoardState), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = ros_c4msgs__msg__BoardState__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        ros_c4msgs__msg__BoardState__fini(&data[i - 1]);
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
ros_c4msgs__msg__BoardState__Sequence__fini(ros_c4msgs__msg__BoardState__Sequence * array)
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
      ros_c4msgs__msg__BoardState__fini(&array->data[i]);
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

ros_c4msgs__msg__BoardState__Sequence *
ros_c4msgs__msg__BoardState__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__msg__BoardState__Sequence * array = (ros_c4msgs__msg__BoardState__Sequence *)allocator.allocate(sizeof(ros_c4msgs__msg__BoardState__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = ros_c4msgs__msg__BoardState__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
ros_c4msgs__msg__BoardState__Sequence__destroy(ros_c4msgs__msg__BoardState__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    ros_c4msgs__msg__BoardState__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
ros_c4msgs__msg__BoardState__Sequence__are_equal(const ros_c4msgs__msg__BoardState__Sequence * lhs, const ros_c4msgs__msg__BoardState__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!ros_c4msgs__msg__BoardState__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
ros_c4msgs__msg__BoardState__Sequence__copy(
  const ros_c4msgs__msg__BoardState__Sequence * input,
  ros_c4msgs__msg__BoardState__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(ros_c4msgs__msg__BoardState);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    ros_c4msgs__msg__BoardState * data =
      (ros_c4msgs__msg__BoardState *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!ros_c4msgs__msg__BoardState__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          ros_c4msgs__msg__BoardState__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!ros_c4msgs__msg__BoardState__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
