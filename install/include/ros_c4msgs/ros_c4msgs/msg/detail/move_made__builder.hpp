// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from ros_c4msgs:msg/MoveMade.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__MOVE_MADE__BUILDER_HPP_
#define ROS_C4MSGS__MSG__DETAIL__MOVE_MADE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "ros_c4msgs/msg/detail/move_made__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace ros_c4msgs
{

namespace msg
{

namespace builder
{

class Init_MoveMade_board_state
{
public:
  explicit Init_MoveMade_board_state(::ros_c4msgs::msg::MoveMade & msg)
  : msg_(msg)
  {}
  ::ros_c4msgs::msg::MoveMade board_state(::ros_c4msgs::msg::MoveMade::_board_state_type arg)
  {
    msg_.board_state = std::move(arg);
    return std::move(msg_);
  }

private:
  ::ros_c4msgs::msg::MoveMade msg_;
};

class Init_MoveMade_move_made
{
public:
  Init_MoveMade_move_made()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveMade_board_state move_made(::ros_c4msgs::msg::MoveMade::_move_made_type arg)
  {
    msg_.move_made = std::move(arg);
    return Init_MoveMade_board_state(msg_);
  }

private:
  ::ros_c4msgs::msg::MoveMade msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::ros_c4msgs::msg::MoveMade>()
{
  return ros_c4msgs::msg::builder::Init_MoveMade_move_made();
}

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__MSG__DETAIL__MOVE_MADE__BUILDER_HPP_
