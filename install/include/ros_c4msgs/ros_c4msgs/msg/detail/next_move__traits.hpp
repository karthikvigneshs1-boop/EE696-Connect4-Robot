// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from ros_c4msgs:msg/NextMove.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__TRAITS_HPP_
#define ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "ros_c4msgs/msg/detail/next_move__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace ros_c4msgs
{

namespace msg
{

inline void to_flow_style_yaml(
  const NextMove & msg,
  std::ostream & out)
{
  out << "{";
  // member: next_move
  {
    out << "next_move: ";
    rosidl_generator_traits::value_to_yaml(msg.next_move, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const NextMove & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: next_move
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "next_move: ";
    rosidl_generator_traits::value_to_yaml(msg.next_move, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const NextMove & msg, bool use_flow_style = false)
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
  const ros_c4msgs::msg::NextMove & msg,
  std::ostream & out, size_t indentation = 0)
{
  ros_c4msgs::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use ros_c4msgs::msg::to_yaml() instead")]]
inline std::string to_yaml(const ros_c4msgs::msg::NextMove & msg)
{
  return ros_c4msgs::msg::to_yaml(msg);
}

template<>
inline const char * data_type<ros_c4msgs::msg::NextMove>()
{
  return "ros_c4msgs::msg::NextMove";
}

template<>
inline const char * name<ros_c4msgs::msg::NextMove>()
{
  return "ros_c4msgs/msg/NextMove";
}

template<>
struct has_fixed_size<ros_c4msgs::msg::NextMove>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<ros_c4msgs::msg::NextMove>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<ros_c4msgs::msg::NextMove>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__TRAITS_HPP_
