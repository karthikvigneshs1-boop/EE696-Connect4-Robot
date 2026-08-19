// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from ros_c4msgs:srv/GetNextMove.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "ros_c4msgs/srv/detail/get_next_move__rosidl_typesupport_introspection_c.h"
#include "ros_c4msgs/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "ros_c4msgs/srv/detail/get_next_move__functions.h"
#include "ros_c4msgs/srv/detail/get_next_move__struct.h"


// Include directives for member types
// Member `move_made`
#include "ros_c4msgs/msg/move_made.h"
// Member `move_made`
#include "ros_c4msgs/msg/detail/move_made__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  ros_c4msgs__srv__GetNextMove_Request__init(message_memory);
}

void ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_fini_function(void * message_memory)
{
  ros_c4msgs__srv__GetNextMove_Request__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_message_member_array[1] = {
  {
    "move_made",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(ros_c4msgs__srv__GetNextMove_Request, move_made),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_message_members = {
  "ros_c4msgs__srv",  // message namespace
  "GetNextMove_Request",  // message name
  1,  // number of fields
  sizeof(ros_c4msgs__srv__GetNextMove_Request),
  ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_message_member_array,  // message members
  ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_message_type_support_handle = {
  0,
  &ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_ros_c4msgs
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, ros_c4msgs, srv, GetNextMove_Request)() {
  ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, ros_c4msgs, msg, MoveMade)();
  if (!ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_message_type_support_handle.typesupport_identifier) {
    ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &ros_c4msgs__srv__GetNextMove_Request__rosidl_typesupport_introspection_c__GetNextMove_Request_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "ros_c4msgs/srv/detail/get_next_move__rosidl_typesupport_introspection_c.h"
// already included above
// #include "ros_c4msgs/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "ros_c4msgs/srv/detail/get_next_move__functions.h"
// already included above
// #include "ros_c4msgs/srv/detail/get_next_move__struct.h"


// Include directives for member types
// Member `next_move`
#include "ros_c4msgs/msg/next_move.h"
// Member `next_move`
#include "ros_c4msgs/msg/detail/next_move__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  ros_c4msgs__srv__GetNextMove_Response__init(message_memory);
}

void ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_fini_function(void * message_memory)
{
  ros_c4msgs__srv__GetNextMove_Response__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_message_member_array[1] = {
  {
    "next_move",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(ros_c4msgs__srv__GetNextMove_Response, next_move),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_message_members = {
  "ros_c4msgs__srv",  // message namespace
  "GetNextMove_Response",  // message name
  1,  // number of fields
  sizeof(ros_c4msgs__srv__GetNextMove_Response),
  ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_message_member_array,  // message members
  ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_message_type_support_handle = {
  0,
  &ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_ros_c4msgs
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, ros_c4msgs, srv, GetNextMove_Response)() {
  ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, ros_c4msgs, msg, NextMove)();
  if (!ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_message_type_support_handle.typesupport_identifier) {
    ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &ros_c4msgs__srv__GetNextMove_Response__rosidl_typesupport_introspection_c__GetNextMove_Response_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "ros_c4msgs/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "ros_c4msgs/srv/detail/get_next_move__rosidl_typesupport_introspection_c.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/service_introspection.h"

// this is intentionally not const to allow initialization later to prevent an initialization race
static rosidl_typesupport_introspection_c__ServiceMembers ros_c4msgs__srv__detail__get_next_move__rosidl_typesupport_introspection_c__GetNextMove_service_members = {
  "ros_c4msgs__srv",  // service namespace
  "GetNextMove",  // service name
  // these two fields are initialized below on the first access
  NULL,  // request message
  // ros_c4msgs__srv__detail__get_next_move__rosidl_typesupport_introspection_c__GetNextMove_Request_message_type_support_handle,
  NULL  // response message
  // ros_c4msgs__srv__detail__get_next_move__rosidl_typesupport_introspection_c__GetNextMove_Response_message_type_support_handle
};

static rosidl_service_type_support_t ros_c4msgs__srv__detail__get_next_move__rosidl_typesupport_introspection_c__GetNextMove_service_type_support_handle = {
  0,
  &ros_c4msgs__srv__detail__get_next_move__rosidl_typesupport_introspection_c__GetNextMove_service_members,
  get_service_typesupport_handle_function,
};

// Forward declaration of request/response type support functions
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, ros_c4msgs, srv, GetNextMove_Request)();

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, ros_c4msgs, srv, GetNextMove_Response)();

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_ros_c4msgs
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, ros_c4msgs, srv, GetNextMove)() {
  if (!ros_c4msgs__srv__detail__get_next_move__rosidl_typesupport_introspection_c__GetNextMove_service_type_support_handle.typesupport_identifier) {
    ros_c4msgs__srv__detail__get_next_move__rosidl_typesupport_introspection_c__GetNextMove_service_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  rosidl_typesupport_introspection_c__ServiceMembers * service_members =
    (rosidl_typesupport_introspection_c__ServiceMembers *)ros_c4msgs__srv__detail__get_next_move__rosidl_typesupport_introspection_c__GetNextMove_service_type_support_handle.data;

  if (!service_members->request_members_) {
    service_members->request_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, ros_c4msgs, srv, GetNextMove_Request)()->data;
  }
  if (!service_members->response_members_) {
    service_members->response_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, ros_c4msgs, srv, GetNextMove_Response)()->data;
  }

  return &ros_c4msgs__srv__detail__get_next_move__rosidl_typesupport_introspection_c__GetNextMove_service_type_support_handle;
}
