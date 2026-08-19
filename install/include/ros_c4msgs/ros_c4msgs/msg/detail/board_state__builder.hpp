// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from ros_c4msgs:msg/BoardState.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__BOARD_STATE__BUILDER_HPP_
#define ROS_C4MSGS__MSG__DETAIL__BOARD_STATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "ros_c4msgs/msg/detail/board_state__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace ros_c4msgs
{

namespace msg
{

namespace builder
{

class Init_BoardState_heights
{
public:
  explicit Init_BoardState_heights(::ros_c4msgs::msg::BoardState & msg)
  : msg_(msg)
  {}
  ::ros_c4msgs::msg::BoardState heights(::ros_c4msgs::msg::BoardState::_heights_type arg)
  {
    msg_.heights = std::move(arg);
    return std::move(msg_);
  }

private:
  ::ros_c4msgs::msg::BoardState msg_;
};

class Init_BoardState_player2
{
public:
  explicit Init_BoardState_player2(::ros_c4msgs::msg::BoardState & msg)
  : msg_(msg)
  {}
  Init_BoardState_heights player2(::ros_c4msgs::msg::BoardState::_player2_type arg)
  {
    msg_.player2 = std::move(arg);
    return Init_BoardState_heights(msg_);
  }

private:
  ::ros_c4msgs::msg::BoardState msg_;
};

class Init_BoardState_player1
{
public:
  Init_BoardState_player1()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_BoardState_player2 player1(::ros_c4msgs::msg::BoardState::_player1_type arg)
  {
    msg_.player1 = std::move(arg);
    return Init_BoardState_player2(msg_);
  }

private:
  ::ros_c4msgs::msg::BoardState msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::ros_c4msgs::msg::BoardState>()
{
  return ros_c4msgs::msg::builder::Init_BoardState_player1();
}

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__MSG__DETAIL__BOARD_STATE__BUILDER_HPP_
