// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from ros_c4msgs:srv/GetNextMove.idl
// generated code does not contain a copyright notice
#include "ros_c4msgs/srv/detail/get_next_move__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"

// Include directives for member types
// Member `move_made`
#include "ros_c4msgs/msg/detail/move_made__functions.h"

bool
ros_c4msgs__srv__GetNextMove_Request__init(ros_c4msgs__srv__GetNextMove_Request * msg)
{
  if (!msg) {
    return false;
  }
  // move_made
  if (!ros_c4msgs__msg__MoveMade__init(&msg->move_made)) {
    ros_c4msgs__srv__GetNextMove_Request__fini(msg);
    return false;
  }
  return true;
}

void
ros_c4msgs__srv__GetNextMove_Request__fini(ros_c4msgs__srv__GetNextMove_Request * msg)
{
  if (!msg) {
    return;
  }
  // move_made
  ros_c4msgs__msg__MoveMade__fini(&msg->move_made);
}

bool
ros_c4msgs__srv__GetNextMove_Request__are_equal(const ros_c4msgs__srv__GetNextMove_Request * lhs, const ros_c4msgs__srv__GetNextMove_Request * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // move_made
  if (!ros_c4msgs__msg__MoveMade__are_equal(
      &(lhs->move_made), &(rhs->move_made)))
  {
    return false;
  }
  return true;
}

bool
ros_c4msgs__srv__GetNextMove_Request__copy(
  const ros_c4msgs__srv__GetNextMove_Request * input,
  ros_c4msgs__srv__GetNextMove_Request * output)
{
  if (!input || !output) {
    return false;
  }
  // move_made
  if (!ros_c4msgs__msg__MoveMade__copy(
      &(input->move_made), &(output->move_made)))
  {
    return false;
  }
  return true;
}

ros_c4msgs__srv__GetNextMove_Request *
ros_c4msgs__srv__GetNextMove_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__srv__GetNextMove_Request * msg = (ros_c4msgs__srv__GetNextMove_Request *)allocator.allocate(sizeof(ros_c4msgs__srv__GetNextMove_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(ros_c4msgs__srv__GetNextMove_Request));
  bool success = ros_c4msgs__srv__GetNextMove_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
ros_c4msgs__srv__GetNextMove_Request__destroy(ros_c4msgs__srv__GetNextMove_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    ros_c4msgs__srv__GetNextMove_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
ros_c4msgs__srv__GetNextMove_Request__Sequence__init(ros_c4msgs__srv__GetNextMove_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__srv__GetNextMove_Request * data = NULL;

  if (size) {
    data = (ros_c4msgs__srv__GetNextMove_Request *)allocator.zero_allocate(size, sizeof(ros_c4msgs__srv__GetNextMove_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = ros_c4msgs__srv__GetNextMove_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        ros_c4msgs__srv__GetNextMove_Request__fini(&data[i - 1]);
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
ros_c4msgs__srv__GetNextMove_Request__Sequence__fini(ros_c4msgs__srv__GetNextMove_Request__Sequence * array)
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
      ros_c4msgs__srv__GetNextMove_Request__fini(&array->data[i]);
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

ros_c4msgs__srv__GetNextMove_Request__Sequence *
ros_c4msgs__srv__GetNextMove_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__srv__GetNextMove_Request__Sequence * array = (ros_c4msgs__srv__GetNextMove_Request__Sequence *)allocator.allocate(sizeof(ros_c4msgs__srv__GetNextMove_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = ros_c4msgs__srv__GetNextMove_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
ros_c4msgs__srv__GetNextMove_Request__Sequence__destroy(ros_c4msgs__srv__GetNextMove_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    ros_c4msgs__srv__GetNextMove_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
ros_c4msgs__srv__GetNextMove_Request__Sequence__are_equal(const ros_c4msgs__srv__GetNextMove_Request__Sequence * lhs, const ros_c4msgs__srv__GetNextMove_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!ros_c4msgs__srv__GetNextMove_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
ros_c4msgs__srv__GetNextMove_Request__Sequence__copy(
  const ros_c4msgs__srv__GetNextMove_Request__Sequence * input,
  ros_c4msgs__srv__GetNextMove_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(ros_c4msgs__srv__GetNextMove_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    ros_c4msgs__srv__GetNextMove_Request * data =
      (ros_c4msgs__srv__GetNextMove_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!ros_c4msgs__srv__GetNextMove_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          ros_c4msgs__srv__GetNextMove_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!ros_c4msgs__srv__GetNextMove_Request__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `next_move`
#include "ros_c4msgs/msg/detail/next_move__functions.h"

bool
ros_c4msgs__srv__GetNextMove_Response__init(ros_c4msgs__srv__GetNextMove_Response * msg)
{
  if (!msg) {
    return false;
  }
  // next_move
  if (!ros_c4msgs__msg__NextMove__init(&msg->next_move)) {
    ros_c4msgs__srv__GetNextMove_Response__fini(msg);
    return false;
  }
  return true;
}

void
ros_c4msgs__srv__GetNextMove_Response__fini(ros_c4msgs__srv__GetNextMove_Response * msg)
{
  if (!msg) {
    return;
  }
  // next_move
  ros_c4msgs__msg__NextMove__fini(&msg->next_move);
}

bool
ros_c4msgs__srv__GetNextMove_Response__are_equal(const ros_c4msgs__srv__GetNextMove_Response * lhs, const ros_c4msgs__srv__GetNextMove_Response * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // next_move
  if (!ros_c4msgs__msg__NextMove__are_equal(
      &(lhs->next_move), &(rhs->next_move)))
  {
    return false;
  }
  return true;
}

bool
ros_c4msgs__srv__GetNextMove_Response__copy(
  const ros_c4msgs__srv__GetNextMove_Response * input,
  ros_c4msgs__srv__GetNextMove_Response * output)
{
  if (!input || !output) {
    return false;
  }
  // next_move
  if (!ros_c4msgs__msg__NextMove__copy(
      &(input->next_move), &(output->next_move)))
  {
    return false;
  }
  return true;
}

ros_c4msgs__srv__GetNextMove_Response *
ros_c4msgs__srv__GetNextMove_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__srv__GetNextMove_Response * msg = (ros_c4msgs__srv__GetNextMove_Response *)allocator.allocate(sizeof(ros_c4msgs__srv__GetNextMove_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(ros_c4msgs__srv__GetNextMove_Response));
  bool success = ros_c4msgs__srv__GetNextMove_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
ros_c4msgs__srv__GetNextMove_Response__destroy(ros_c4msgs__srv__GetNextMove_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    ros_c4msgs__srv__GetNextMove_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
ros_c4msgs__srv__GetNextMove_Response__Sequence__init(ros_c4msgs__srv__GetNextMove_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__srv__GetNextMove_Response * data = NULL;

  if (size) {
    data = (ros_c4msgs__srv__GetNextMove_Response *)allocator.zero_allocate(size, sizeof(ros_c4msgs__srv__GetNextMove_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = ros_c4msgs__srv__GetNextMove_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        ros_c4msgs__srv__GetNextMove_Response__fini(&data[i - 1]);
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
ros_c4msgs__srv__GetNextMove_Response__Sequence__fini(ros_c4msgs__srv__GetNextMove_Response__Sequence * array)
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
      ros_c4msgs__srv__GetNextMove_Response__fini(&array->data[i]);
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

ros_c4msgs__srv__GetNextMove_Response__Sequence *
ros_c4msgs__srv__GetNextMove_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__srv__GetNextMove_Response__Sequence * array = (ros_c4msgs__srv__GetNextMove_Response__Sequence *)allocator.allocate(sizeof(ros_c4msgs__srv__GetNextMove_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = ros_c4msgs__srv__GetNextMove_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
ros_c4msgs__srv__GetNextMove_Response__Sequence__destroy(ros_c4msgs__srv__GetNextMove_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    ros_c4msgs__srv__GetNextMove_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
ros_c4msgs__srv__GetNextMove_Response__Sequence__are_equal(const ros_c4msgs__srv__GetNextMove_Response__Sequence * lhs, const ros_c4msgs__srv__GetNextMove_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!ros_c4msgs__srv__GetNextMove_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
ros_c4msgs__srv__GetNextMove_Response__Sequence__copy(
  const ros_c4msgs__srv__GetNextMove_Response__Sequence * input,
  ros_c4msgs__srv__GetNextMove_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(ros_c4msgs__srv__GetNextMove_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    ros_c4msgs__srv__GetNextMove_Response * data =
      (ros_c4msgs__srv__GetNextMove_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!ros_c4msgs__srv__GetNextMove_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          ros_c4msgs__srv__GetNextMove_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!ros_c4msgs__srv__GetNextMove_Response__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
