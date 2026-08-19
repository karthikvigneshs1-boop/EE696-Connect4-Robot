// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from ros_c4msgs:msg/BoardState.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__BOARD_STATE__TRAITS_HPP_
#define ROS_C4MSGS__MSG__DETAIL__BOARD_STATE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "ros_c4msgs/msg/detail/board_state__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace ros_c4msgs
{

namespace msg
{

inline void to_flow_style_yaml(
  const BoardState & msg,
  std::ostream & out)
{
  out << "{";
  // member: player1
  {
    out << "player1: ";
    rosidl_generator_traits::value_to_yaml(msg.player1, out);
    out << ", ";
  }

  // member: player2
  {
    out << "player2: ";
    rosidl_generator_traits::value_to_yaml(msg.player2, out);
    out << ", ";
  }

  // member: heights
  {
    if (msg.heights.size() == 0) {
      out << "heights: []";
    } else {
      out << "heights: [";
      size_t pending_items = msg.heights.size();
      for (auto item : msg.heights) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const BoardState & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: player1
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "player1: ";
    rosidl_generator_traits::value_to_yaml(msg.player1, out);
    out << "\n";
  }

  // member: player2
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "player2: ";
    rosidl_generator_traits::value_to_yaml(msg.player2, out);
    out << "\n";
  }

  // member: heights
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.heights.size() == 0) {
      out << "heights: []\n";
    } else {
      out << "heights:\n";
      for (auto item : msg.heights) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const BoardState & msg, bool use_flow_style = false)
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
  const ros_c4msgs::msg::BoardState & msg,
  std::ostream & out, size_t indentation = 0)
{
  ros_c4msgs::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use ros_c4msgs::msg::to_yaml() instead")]]
inline std::string to_yaml(const ros_c4msgs::msg::BoardState & msg)
{
  return ros_c4msgs::msg::to_yaml(msg);
}

template<>
inline const char * data_type<ros_c4msgs::msg::BoardState>()
{
  return "ros_c4msgs::msg::BoardState";
}

template<>
inline const char * name<ros_c4msgs::msg::BoardState>()
{
  return "ros_c4msgs/msg/BoardState";
}

template<>
struct has_fixed_size<ros_c4msgs::msg::BoardState>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<ros_c4msgs::msg::BoardState>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<ros_c4msgs::msg::BoardState>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // ROS_C4MSGS__MSG__DETAIL__BOARD_STATE__TRAITS_HPP_
