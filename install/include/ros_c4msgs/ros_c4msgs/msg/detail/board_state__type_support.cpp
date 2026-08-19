// generated from rosidl_typesupport_introspection_cpp/resource/idl__type_support.cpp.em
// with input from ros_c4msgs:msg/BoardState.idl
// generated code does not contain a copyright notice

#include "array"
#include "cstddef"
#include "string"
#include "vector"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_interface/macros.h"
#include "ros_c4msgs/msg/detail/board_state__struct.hpp"
#include "rosidl_typesupport_introspection_cpp/field_types.hpp"
#include "rosidl_typesupport_introspection_cpp/identifier.hpp"
#include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
#include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace ros_c4msgs
{

namespace msg
{

namespace rosidl_typesupport_introspection_cpp
{

void BoardState_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) ros_c4msgs::msg::BoardState(_init);
}

void BoardState_fini_function(void * message_memory)
{
  auto typed_message = static_cast<ros_c4msgs::msg::BoardState *>(message_memory);
  typed_message->~BoardState();
}

size_t size_function__BoardState__heights(const void * untyped_member)
{
  (void)untyped_member;
  return 7;
}

const void * get_const_function__BoardState__heights(const void * untyped_member, size_t index)
{
  const auto & member =
    *reinterpret_cast<const std::array<uint8_t, 7> *>(untyped_member);
  return &member[index];
}

void * get_function__BoardState__heights(void * untyped_member, size_t index)
{
  auto & member =
    *reinterpret_cast<std::array<uint8_t, 7> *>(untyped_member);
  return &member[index];
}

void fetch_function__BoardState__heights(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const auto & item = *reinterpret_cast<const uint8_t *>(
    get_const_function__BoardState__heights(untyped_member, index));
  auto & value = *reinterpret_cast<uint8_t *>(untyped_value);
  value = item;
}

void assign_function__BoardState__heights(
  void * untyped_member, size_t index, const void * untyped_value)
{
  auto & item = *reinterpret_cast<uint8_t *>(
    get_function__BoardState__heights(untyped_member, index));
  const auto & value = *reinterpret_cast<const uint8_t *>(untyped_value);
  item = value;
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember BoardState_message_member_array[3] = {
  {
    "player1",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_UINT64,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(ros_c4msgs::msg::BoardState, player1),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "player2",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_UINT64,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(ros_c4msgs::msg::BoardState, player2),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "heights",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    true,  // is array
    7,  // array size
    false,  // is upper bound
    offsetof(ros_c4msgs::msg::BoardState, heights),  // bytes offset in struct
    nullptr,  // default value
    size_function__BoardState__heights,  // size() function pointer
    get_const_function__BoardState__heights,  // get_const(index) function pointer
    get_function__BoardState__heights,  // get(index) function pointer
    fetch_function__BoardState__heights,  // fetch(index, &value) function pointer
    assign_function__BoardState__heights,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers BoardState_message_members = {
  "ros_c4msgs::msg",  // message namespace
  "BoardState",  // message name
  3,  // number of fields
  sizeof(ros_c4msgs::msg::BoardState),
  BoardState_message_member_array,  // message members
  BoardState_init_function,  // function to initialize message memory (memory has to be allocated)
  BoardState_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t BoardState_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &BoardState_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace msg

}  // namespace ros_c4msgs


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<ros_c4msgs::msg::BoardState>()
{
  return &::ros_c4msgs::msg::rosidl_typesupport_introspection_cpp::BoardState_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, ros_c4msgs, msg, BoardState)() {
  return &::ros_c4msgs::msg::rosidl_typesupport_introspection_cpp::BoardState_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif
