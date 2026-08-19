// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from ros_c4msgs:srv/PlaceCounter.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__SRV__DETAIL__PLACE_COUNTER__TRAITS_HPP_
#define ROS_C4MSGS__SRV__DETAIL__PLACE_COUNTER__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "ros_c4msgs/srv/detail/place_counter__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'next_move'
#include "ros_c4msgs/msg/detail/next_move__traits.hpp"

namespace ros_c4msgs
{

namespace srv
{

inline void to_flow_style_yaml(
  const PlaceCounter_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: next_move
  {
    out << "next_move: ";
    to_flow_style_yaml(msg.next_move, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const PlaceCounter_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: next_move
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "next_move:\n";
    to_block_style_yaml(msg.next_move, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const PlaceCounter_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace ros_c4msgs

namespace rosidl_generator_traits
{

[[deprecated("use ros_c4msgs::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const ros_c4msgs::srv::PlaceCounter_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  ros_c4msgs::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use ros_c4msgs::srv::to_yaml() instead")]]
inline std::string to_yaml(const ros_c4msgs::srv::PlaceCounter_Request & msg)
{
  return ros_c4msgs::srv::to_yaml(msg);
}

template<>
inline const char * data_type<ros_c4msgs::srv::PlaceCounter_Request>()
{
  return "ros_c4msgs::srv::PlaceCounter_Request";
}

template<>
inline const char * name<ros_c4msgs::srv::PlaceCounter_Request>()
{
  return "ros_c4msgs/srv/PlaceCounter_Request";
}

template<>
struct has_fixed_size<ros_c4msgs::srv::PlaceCounter_Request>
  : std::integral_constant<bool, has_fixed_size<ros_c4msgs::msg::NextMove>::value> {};

template<>
struct has_bounded_size<ros_c4msgs::srv::PlaceCounter_Request>
  : std::integral_constant<bool, has_bounded_size<ros_c4msgs::msg::NextMove>::value> {};

template<>
struct is_message<ros_c4msgs::srv::PlaceCounter_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace ros_c4msgs
{

namespace srv
{

inline void to_flow_style_yaml(
  const PlaceCounter_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: success
  {
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const PlaceCounter_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: success
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const PlaceCounter_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace ros_c4msgs

namespace rosidl_generator_traits
{

[[deprecated("use ros_c4msgs::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const ros_c4msgs::srv::PlaceCounter_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  ros_c4msgs::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use ros_c4msgs::srv::to_yaml() instead")]]
inline std::string to_yaml(const ros_c4msgs::srv::PlaceCounter_Response & msg)
{
  return ros_c4msgs::srv::to_yaml(msg);
}

template<>
inline const char * data_type<ros_c4msgs::srv::PlaceCounter_Response>()
{
  return "ros_c4msgs::srv::PlaceCounter_Response";
}

template<>
inline const char * name<ros_c4msgs::srv::PlaceCounter_Response>()
{
  return "ros_c4msgs/srv/PlaceCounter_Response";
}

template<>
struct has_fixed_size<ros_c4msgs::srv::PlaceCounter_Response>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<ros_c4msgs::srv::PlaceCounter_Response>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<ros_c4msgs::srv::PlaceCounter_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<ros_c4msgs::srv::PlaceCounter>()
{
  return "ros_c4msgs::srv::PlaceCounter";
}

template<>
inline const char * name<ros_c4msgs::srv::PlaceCounter>()
{
  return "ros_c4msgs/srv/PlaceCounter";
}

template<>
struct has_fixed_size<ros_c4msgs::srv::PlaceCounter>
  : std::integral_constant<
    bool,
    has_fixed_size<ros_c4msgs::srv::PlaceCounter_Request>::value &&
    has_fixed_size<ros_c4msgs::srv::PlaceCounter_Response>::value
  >
{
};

template<>
struct has_bounded_size<ros_c4msgs::srv::PlaceCounter>
  : std::integral_constant<
    bool,
    has_bounded_size<ros_c4msgs::srv::PlaceCounter_Request>::value &&
    has_bounded_size<ros_c4msgs::srv::PlaceCounter_Response>::value
  >
{
};

template<>
struct is_service<ros_c4msgs::srv::PlaceCounter>
  : std::true_type
{
};

template<>
struct is_service_request<ros_c4msgs::srv::PlaceCounter_Request>
  : std::true_type
{
};

template<>
struct is_service_response<ros_c4msgs::srv::PlaceCounter_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // ROS_C4MSGS__SRV__DETAIL__PLACE_COUNTER__TRAITS_HPP_
