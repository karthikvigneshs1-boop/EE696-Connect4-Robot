// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from ros_c4msgs:msg/ArmState.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "ros_c4msgs/msg/detail/arm_state__rosidl_typesupport_introspection_c.h"
#include "ros_c4msgs/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "ros_c4msgs/msg/detail/arm_state__functions.h"
#include "ros_c4msgs/msg/detail/arm_state__struct.h"


// Include directives for member types
// Member `status`
#include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void ros_c4msgs__msg__ArmState__rosidl_typesupport_introspection_c__ArmState_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  ros_c4msgs__msg__ArmState__init(message_memory);
}

void ros_c4msgs__msg__ArmState__rosidl_typesupport_introspection_c__ArmState_fini_function(void * message_memory)
{
  ros_c4msgs__msg__ArmState__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember ros_c4msgs__msg__ArmState__rosidl_typesupport_introspection_c__ArmState_message_member_array[1] = {
  {
    "status",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(ros_c4msgs__msg__ArmState, status),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers ros_c4msgs__msg__ArmState__rosidl_typesupport_introspection_c__ArmState_message_members = {
  "ros_c4msgs__msg",  // message namespace
  "ArmState",  // message name
  1,  // number of fields
  sizeof(ros_c4msgs__msg__ArmState),
  ros_c4msgs__msg__ArmState__rosidl_typesupport_introspection_c__ArmState_message_member_array,  // message members
  ros_c4msgs__msg__ArmState__rosidl_typesupport_introspection_c__ArmState_init_function,  // function to initialize message memory (memory has to be allocated)
  ros_c4msgs__msg__ArmState__rosidl_typesupport_introspection_c__ArmState_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t ros_c4msgs__msg__ArmState__rosidl_typesupport_introspection_c__ArmState_message_type_support_handle = {
  0,
  &ros_c4msgs__msg__ArmState__rosidl_typesupport_introspection_c__ArmState_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_ros_c4msgs
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, ros_c4msgs, msg, ArmState)() {
  if (!ros_c4msgs__msg__ArmState__rosidl_typesupport_introspection_c__ArmState_message_type_support_handle.typesupport_identifier) {
    ros_c4msgs__msg__ArmState__rosidl_typesupport_introspection_c__ArmState_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &ros_c4msgs__msg__ArmState__rosidl_typesupport_introspection_c__ArmState_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
