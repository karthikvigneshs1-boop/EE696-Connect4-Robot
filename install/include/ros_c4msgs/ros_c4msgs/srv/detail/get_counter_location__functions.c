// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from ros_c4msgs:srv/GetCounterLocation.idl
// generated code does not contain a copyright notice
#include "ros_c4msgs/srv/detail/get_counter_location__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"

// Include directives for member types
// Member `colour`
#include "rosidl_runtime_c/string_functions.h"

bool
ros_c4msgs__srv__GetCounterLocation_Request__init(ros_c4msgs__srv__GetCounterLocation_Request * msg)
{
  if (!msg) {
    return false;
  }
  // colour
  if (!rosidl_runtime_c__String__init(&msg->colour)) {
    ros_c4msgs__srv__GetCounterLocation_Request__fini(msg);
    return false;
  }
  return true;
}

void
ros_c4msgs__srv__GetCounterLocation_Request__fini(ros_c4msgs__srv__GetCounterLocation_Request * msg)
{
  if (!msg) {
    return;
  }
  // colour
  rosidl_runtime_c__String__fini(&msg->colour);
}

bool
ros_c4msgs__srv__GetCounterLocation_Request__are_equal(const ros_c4msgs__srv__GetCounterLocation_Request * lhs, const ros_c4msgs__srv__GetCounterLocation_Request * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // colour
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->colour), &(rhs->colour)))
  {
    return false;
  }
  return true;
}

bool
ros_c4msgs__srv__GetCounterLocation_Request__copy(
  const ros_c4msgs__srv__GetCounterLocation_Request * input,
  ros_c4msgs__srv__GetCounterLocation_Request * output)
{
  if (!input || !output) {
    return false;
  }
  // colour
  if (!rosidl_runtime_c__String__copy(
      &(input->colour), &(output->colour)))
  {
    return false;
  }
  return true;
}

ros_c4msgs__srv__GetCounterLocation_Request *
ros_c4msgs__srv__GetCounterLocation_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__srv__GetCounterLocation_Request * msg = (ros_c4msgs__srv__GetCounterLocation_Request *)allocator.allocate(sizeof(ros_c4msgs__srv__GetCounterLocation_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(ros_c4msgs__srv__GetCounterLocation_Request));
  bool success = ros_c4msgs__srv__GetCounterLocation_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
ros_c4msgs__srv__GetCounterLocation_Request__destroy(ros_c4msgs__srv__GetCounterLocation_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    ros_c4msgs__srv__GetCounterLocation_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
ros_c4msgs__srv__GetCounterLocation_Request__Sequence__init(ros_c4msgs__srv__GetCounterLocation_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__srv__GetCounterLocation_Request * data = NULL;

  if (size) {
    data = (ros_c4msgs__srv__GetCounterLocation_Request *)allocator.zero_allocate(size, sizeof(ros_c4msgs__srv__GetCounterLocation_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = ros_c4msgs__srv__GetCounterLocation_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        ros_c4msgs__srv__GetCounterLocation_Request__fini(&data[i - 1]);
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
ros_c4msgs__srv__GetCounterLocation_Request__Sequence__fini(ros_c4msgs__srv__GetCounterLocation_Request__Sequence * array)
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
      ros_c4msgs__srv__GetCounterLocation_Request__fini(&array->data[i]);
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

ros_c4msgs__srv__GetCounterLocation_Request__Sequence *
ros_c4msgs__srv__GetCounterLocation_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__srv__GetCounterLocation_Request__Sequence * array = (ros_c4msgs__srv__GetCounterLocation_Request__Sequence *)allocator.allocate(sizeof(ros_c4msgs__srv__GetCounterLocation_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = ros_c4msgs__srv__GetCounterLocation_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
ros_c4msgs__srv__GetCounterLocation_Request__Sequence__destroy(ros_c4msgs__srv__GetCounterLocation_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    ros_c4msgs__srv__GetCounterLocation_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
ros_c4msgs__srv__GetCounterLocation_Request__Sequence__are_equal(const ros_c4msgs__srv__GetCounterLocation_Request__Sequence * lhs, const ros_c4msgs__srv__GetCounterLocation_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!ros_c4msgs__srv__GetCounterLocation_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
ros_c4msgs__srv__GetCounterLocation_Request__Sequence__copy(
  const ros_c4msgs__srv__GetCounterLocation_Request__Sequence * input,
  ros_c4msgs__srv__GetCounterLocation_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(ros_c4msgs__srv__GetCounterLocation_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    ros_c4msgs__srv__GetCounterLocation_Request * data =
      (ros_c4msgs__srv__GetCounterLocation_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!ros_c4msgs__srv__GetCounterLocation_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          ros_c4msgs__srv__GetCounterLocation_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!ros_c4msgs__srv__GetCounterLocation_Request__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `point`
#include "geometry_msgs/msg/detail/point__functions.h"

bool
ros_c4msgs__srv__GetCounterLocation_Response__init(ros_c4msgs__srv__GetCounterLocation_Response * msg)
{
  if (!msg) {
    return false;
  }
  // point
  if (!geometry_msgs__msg__Point__init(&msg->point)) {
    ros_c4msgs__srv__GetCounterLocation_Response__fini(msg);
    return false;
  }
  // counter_found
  return true;
}

void
ros_c4msgs__srv__GetCounterLocation_Response__fini(ros_c4msgs__srv__GetCounterLocation_Response * msg)
{
  if (!msg) {
    return;
  }
  // point
  geometry_msgs__msg__Point__fini(&msg->point);
  // counter_found
}

bool
ros_c4msgs__srv__GetCounterLocation_Response__are_equal(const ros_c4msgs__srv__GetCounterLocation_Response * lhs, const ros_c4msgs__srv__GetCounterLocation_Response * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // point
  if (!geometry_msgs__msg__Point__are_equal(
      &(lhs->point), &(rhs->point)))
  {
    return false;
  }
  // counter_found
  if (lhs->counter_found != rhs->counter_found) {
    return false;
  }
  return true;
}

bool
ros_c4msgs__srv__GetCounterLocation_Response__copy(
  const ros_c4msgs__srv__GetCounterLocation_Response * input,
  ros_c4msgs__srv__GetCounterLocation_Response * output)
{
  if (!input || !output) {
    return false;
  }
  // point
  if (!geometry_msgs__msg__Point__copy(
      &(input->point), &(output->point)))
  {
    return false;
  }
  // counter_found
  output->counter_found = input->counter_found;
  return true;
}

ros_c4msgs__srv__GetCounterLocation_Response *
ros_c4msgs__srv__GetCounterLocation_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__srv__GetCounterLocation_Response * msg = (ros_c4msgs__srv__GetCounterLocation_Response *)allocator.allocate(sizeof(ros_c4msgs__srv__GetCounterLocation_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(ros_c4msgs__srv__GetCounterLocation_Response));
  bool success = ros_c4msgs__srv__GetCounterLocation_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
ros_c4msgs__srv__GetCounterLocation_Response__destroy(ros_c4msgs__srv__GetCounterLocation_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    ros_c4msgs__srv__GetCounterLocation_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
ros_c4msgs__srv__GetCounterLocation_Response__Sequence__init(ros_c4msgs__srv__GetCounterLocation_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__srv__GetCounterLocation_Response * data = NULL;

  if (size) {
    data = (ros_c4msgs__srv__GetCounterLocation_Response *)allocator.zero_allocate(size, sizeof(ros_c4msgs__srv__GetCounterLocation_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = ros_c4msgs__srv__GetCounterLocation_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        ros_c4msgs__srv__GetCounterLocation_Response__fini(&data[i - 1]);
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
ros_c4msgs__srv__GetCounterLocation_Response__Sequence__fini(ros_c4msgs__srv__GetCounterLocation_Response__Sequence * array)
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
      ros_c4msgs__srv__GetCounterLocation_Response__fini(&array->data[i]);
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

ros_c4msgs__srv__GetCounterLocation_Response__Sequence *
ros_c4msgs__srv__GetCounterLocation_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  ros_c4msgs__srv__GetCounterLocation_Response__Sequence * array = (ros_c4msgs__srv__GetCounterLocation_Response__Sequence *)allocator.allocate(sizeof(ros_c4msgs__srv__GetCounterLocation_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = ros_c4msgs__srv__GetCounterLocation_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
ros_c4msgs__srv__GetCounterLocation_Response__Sequence__destroy(ros_c4msgs__srv__GetCounterLocation_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    ros_c4msgs__srv__GetCounterLocation_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
ros_c4msgs__srv__GetCounterLocation_Response__Sequence__are_equal(const ros_c4msgs__srv__GetCounterLocation_Response__Sequence * lhs, const ros_c4msgs__srv__GetCounterLocation_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!ros_c4msgs__srv__GetCounterLocation_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
ros_c4msgs__srv__GetCounterLocation_Response__Sequence__copy(
  const ros_c4msgs__srv__GetCounterLocation_Response__Sequence * input,
  ros_c4msgs__srv__GetCounterLocation_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(ros_c4msgs__srv__GetCounterLocation_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    ros_c4msgs__srv__GetCounterLocation_Response * data =
      (ros_c4msgs__srv__GetCounterLocation_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!ros_c4msgs__srv__GetCounterLocation_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          ros_c4msgs__srv__GetCounterLocation_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!ros_c4msgs__srv__GetCounterLocation_Response__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
