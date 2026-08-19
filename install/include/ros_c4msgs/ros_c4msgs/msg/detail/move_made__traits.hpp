// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from ros_c4msgs:msg/MoveMade.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__MOVE_MADE__TRAITS_HPP_
#define ROS_C4MSGS__MSG__DETAIL__MOVE_MADE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "ros_c4msgs/msg/detail/move_made__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'board_state'
#include "ros_c4msgs/msg/detail/board_state__traits.hpp"

namespace ros_c4msgs
{

namespace msg
{

inline void to_flow_style_yaml(
  const MoveMade & msg,
  std::ostream & out)
{
  out << "{";
  // member: move_made
  {
    out << "move_made: ";
    rosidl_generator_traits::value_to_yaml(msg.move_made, out);
    out << ", ";
  }

  // member: board_state
  {
    out << "board_state: ";
    to_flow_style_yaml(msg.board_state, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const MoveMade & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: move_made
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "move_made: ";
    rosidl_generator_traits::value_to_yaml(msg.move_made, out);
    out << "\n";
  }

  // member: board_state
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "board_state:\n";
    to_block_style_yaml(msg.board_state, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MoveMade & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace ros_c4msgs

namespace rosidl_generator_traits
{

[[deprecated("use ros_c4msgs::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const ros_c4msgs::msg::MoveMade & msg,
  std::ostream & out, size_t indentation = 0)
{
  ros_c4msgs::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use ros_c4msgs::msg::to_yaml() instead")]]
inline std::string to_yaml(const ros_c4msgs::msg::MoveMade & msg)
{
  return ros_c4msgs::msg::to_yaml(msg);
}

template<>
inline const char * data_type<ros_c4msgs::msg::MoveMade>()
{
  return "ros_c4msgs::msg::MoveMade";
}

template<>
inline const char * name<ros_c4msgs::msg::MoveMade>()
{
  return "ros_c4msgs/msg/MoveMade";
}

template<>
struct has_fixed_size<ros_c4msgs::msg::MoveMade>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<ros_c4msgs::msg::MoveMade>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<ros_c4msgs::msg::MoveMade>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // ROS_C4MSGS__MSG__DETAIL__MOVE_MADE__TRAITS_HPP_
