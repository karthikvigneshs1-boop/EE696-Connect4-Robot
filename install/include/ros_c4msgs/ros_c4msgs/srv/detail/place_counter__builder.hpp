// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from ros_c4msgs:srv/PlaceCounter.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__SRV__DETAIL__PLACE_COUNTER__BUILDER_HPP_
#define ROS_C4MSGS__SRV__DETAIL__PLACE_COUNTER__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "ros_c4msgs/srv/detail/place_counter__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace ros_c4msgs
{

namespace srv
{

namespace builder
{

class Init_PlaceCounter_Request_next_move
{
public:
  Init_PlaceCounter_Request_next_move()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::ros_c4msgs::srv::PlaceCounter_Request next_move(::ros_c4msgs::srv::PlaceCounter_Request::_next_move_type arg)
  {
    msg_.next_move = std::move(arg);
    return std::move(msg_);
  }

private:
  ::ros_c4msgs::srv::PlaceCounter_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::ros_c4msgs::srv::PlaceCounter_Request>()
{
  return ros_c4msgs::srv::builder::Init_PlaceCounter_Request_next_move();
}

}  // namespace ros_c4msgs


namespace ros_c4msgs
{

namespace srv
{

namespace builder
{

class Init_PlaceCounter_Response_success
{
public:
  Init_PlaceCounter_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::ros_c4msgs::srv::PlaceCounter_Response success(::ros_c4msgs::srv::PlaceCounter_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return std::move(msg_);
  }

private:
  ::ros_c4msgs::srv::PlaceCounter_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::ros_c4msgs::srv::PlaceCounter_Response>()
{
  return ros_c4msgs::srv::builder::Init_PlaceCounter_Response_success();
}

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__SRV__DETAIL__PLACE_COUNTER__BUILDER_HPP_
