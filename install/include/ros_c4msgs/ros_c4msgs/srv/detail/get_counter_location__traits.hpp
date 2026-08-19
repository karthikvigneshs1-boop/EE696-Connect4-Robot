// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from ros_c4msgs:srv/GetCounterLocation.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__TRAITS_HPP_
#define ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "ros_c4msgs/srv/detail/get_counter_location__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace ros_c4msgs
{

namespace srv
{

inline void to_flow_style_yaml(
  const GetCounterLocation_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: colour
  {
    out << "colour: ";
    rosidl_generator_traits::value_to_yaml(msg.colour, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const GetCounterLocation_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: colour
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "colour: ";
    rosidl_generator_traits::value_to_yaml(msg.colour, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const GetCounterLocation_Request & msg, bool use_flow_style = false)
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
  const ros_c4msgs::srv::GetCounterLocation_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  ros_c4msgs::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use ros_c4msgs::srv::to_yaml() instead")]]
inline std::string to_yaml(const ros_c4msgs::srv::GetCounterLocation_Request & msg)
{
  return ros_c4msgs::srv::to_yaml(msg);
}

template<>
inline const char * data_type<ros_c4msgs::srv::GetCounterLocation_Request>()
{
  return "ros_c4msgs::srv::GetCounterLocation_Request";
}

template<>
inline const char * name<ros_c4msgs::srv::GetCounterLocation_Request>()
{
  return "ros_c4msgs/srv/GetCounterLocation_Request";
}

template<>
struct has_fixed_size<ros_c4msgs::srv::GetCounterLocation_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<ros_c4msgs::srv::GetCounterLocation_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<ros_c4msgs::srv::GetCounterLocation_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'point'
#include "geometry_msgs/msg/detail/point__traits.hpp"

namespace ros_c4msgs
{

namespace srv
{

inline void to_flow_style_yaml(
  const GetCounterLocation_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: point
  {
    out << "point: ";
    to_flow_style_yaml(msg.point, out);
    out << ", ";
  }

  // member: counter_found
  {
    out << "counter_found: ";
    rosidl_generator_traits::value_to_yaml(msg.counter_found, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const GetCounterLocation_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: point
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "point:\n";
    to_block_style_yaml(msg.point, out, indentation + 2);
  }

  // member: counter_found
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "counter_found: ";
    rosidl_generator_traits::value_to_yaml(msg.counter_found, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const GetCounterLocation_Response & msg, bool use_flow_style = false)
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
  const ros_c4msgs::srv::GetCounterLocation_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  ros_c4msgs::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use ros_c4msgs::srv::to_yaml() instead")]]
inline std::string to_yaml(const ros_c4msgs::srv::GetCounterLocation_Response & msg)
{
  return ros_c4msgs::srv::to_yaml(msg);
}

template<>
inline const char * data_type<ros_c4msgs::srv::GetCounterLocation_Response>()
{
  return "ros_c4msgs::srv::GetCounterLocation_Response";
}

template<>
inline const char * name<ros_c4msgs::srv::GetCounterLocation_Response>()
{
  return "ros_c4msgs/srv/GetCounterLocation_Response";
}

template<>
struct has_fixed_size<ros_c4msgs::srv::GetCounterLocation_Response>
  : std::integral_constant<bool, has_fixed_size<geometry_msgs::msg::Point>::value> {};

template<>
struct has_bounded_size<ros_c4msgs::srv::GetCounterLocation_Response>
  : std::integral_constant<bool, has_bounded_size<geometry_msgs::msg::Point>::value> {};

template<>
struct is_message<ros_c4msgs::srv::GetCounterLocation_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<ros_c4msgs::srv::GetCounterLocation>()
{
  return "ros_c4msgs::srv::GetCounterLocation";
}

template<>
inline const char * name<ros_c4msgs::srv::GetCounterLocation>()
{
  return "ros_c4msgs/srv/GetCounterLocation";
}

template<>
struct has_fixed_size<ros_c4msgs::srv::GetCounterLocation>
  : std::integral_constant<
    bool,
    has_fixed_size<ros_c4msgs::srv::GetCounterLocation_Request>::value &&
    has_fixed_size<ros_c4msgs::srv::GetCounterLocation_Response>::value
  >
{
};

template<>
struct has_bounded_size<ros_c4msgs::srv::GetCounterLocation>
  : std::integral_constant<
    bool,
    has_bounded_size<ros_c4msgs::srv::GetCounterLocation_Request>::value &&
    has_bounded_size<ros_c4msgs::srv::GetCounterLocation_Response>::value
  >
{
};

template<>
struct is_service<ros_c4msgs::srv::GetCounterLocation>
  : std::true_type
{
};

template<>
struct is_service_request<ros_c4msgs::srv::GetCounterLocation_Request>
  : std::true_type
{
};

template<>
struct is_service_response<ros_c4msgs::srv::GetCounterLocation_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__TRAITS_HPP_
