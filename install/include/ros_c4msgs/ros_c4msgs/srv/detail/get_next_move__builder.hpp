// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from ros_c4msgs:srv/GetNextMove.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__SRV__DETAIL__GET_NEXT_MOVE__BUILDER_HPP_
#define ROS_C4MSGS__SRV__DETAIL__GET_NEXT_MOVE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "ros_c4msgs/srv/detail/get_next_move__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace ros_c4msgs
{

namespace srv
{

namespace builder
{

class Init_GetNextMove_Request_move_made
{
public:
  Init_GetNextMove_Request_move_made()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::ros_c4msgs::srv::GetNextMove_Request move_made(::ros_c4msgs::srv::GetNextMove_Request::_move_made_type arg)
  {
    msg_.move_made = std::move(arg);
    return std::move(msg_);
  }

private:
  ::ros_c4msgs::srv::GetNextMove_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::ros_c4msgs::srv::GetNextMove_Request>()
{
  return ros_c4msgs::srv::builder::Init_GetNextMove_Request_move_made();
}

}  // namespace ros_c4msgs


namespace ros_c4msgs
{

namespace srv
{

namespace builder
{

class Init_GetNextMove_Response_next_move
{
public:
  Init_GetNextMove_Response_next_move()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::ros_c4msgs::srv::GetNextMove_Response next_move(::ros_c4msgs::srv::GetNextMove_Response::_next_move_type arg)
  {
    msg_.next_move = std::move(arg);
    return std::move(msg_);
  }

private:
  ::ros_c4msgs::srv::GetNextMove_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::ros_c4msgs::srv::GetNextMove_Response>()
{
  return ros_c4msgs::srv::builder::Init_GetNextMove_Response_next_move();
}

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__SRV__DETAIL__GET_NEXT_MOVE__BUILDER_HPP_
