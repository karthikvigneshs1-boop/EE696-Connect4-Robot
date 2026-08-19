// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from ros_c4msgs:srv/GetCounterLocation.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__BUILDER_HPP_
#define ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "ros_c4msgs/srv/detail/get_counter_location__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace ros_c4msgs
{

namespace srv
{

namespace builder
{

class Init_GetCounterLocation_Request_colour
{
public:
  Init_GetCounterLocation_Request_colour()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::ros_c4msgs::srv::GetCounterLocation_Request colour(::ros_c4msgs::srv::GetCounterLocation_Request::_colour_type arg)
  {
    msg_.colour = std::move(arg);
    return std::move(msg_);
  }

private:
  ::ros_c4msgs::srv::GetCounterLocation_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::ros_c4msgs::srv::GetCounterLocation_Request>()
{
  return ros_c4msgs::srv::builder::Init_GetCounterLocation_Request_colour();
}

}  // namespace ros_c4msgs


namespace ros_c4msgs
{

namespace srv
{

namespace builder
{

class Init_GetCounterLocation_Response_counter_found
{
public:
  explicit Init_GetCounterLocation_Response_counter_found(::ros_c4msgs::srv::GetCounterLocation_Response & msg)
  : msg_(msg)
  {}
  ::ros_c4msgs::srv::GetCounterLocation_Response counter_found(::ros_c4msgs::srv::GetCounterLocation_Response::_counter_found_type arg)
  {
    msg_.counter_found = std::move(arg);
    return std::move(msg_);
  }

private:
  ::ros_c4msgs::srv::GetCounterLocation_Response msg_;
};

class Init_GetCounterLocation_Response_point
{
public:
  Init_GetCounterLocation_Response_point()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GetCounterLocation_Response_counter_found point(::ros_c4msgs::srv::GetCounterLocation_Response::_point_type arg)
  {
    msg_.point = std::move(arg);
    return Init_GetCounterLocation_Response_counter_found(msg_);
  }

private:
  ::ros_c4msgs::srv::GetCounterLocation_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::ros_c4msgs::srv::GetCounterLocation_Response>()
{
  return ros_c4msgs::srv::builder::Init_GetCounterLocation_Response_point();
}

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__BUILDER_HPP_
