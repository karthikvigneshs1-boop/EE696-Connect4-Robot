// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from ros_c4msgs:msg/NextMove.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__BUILDER_HPP_
#define ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "ros_c4msgs/msg/detail/next_move__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace ros_c4msgs
{

namespace msg
{

namespace builder
{

class Init_NextMove_next_move
{
public:
  Init_NextMove_next_move()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::ros_c4msgs::msg::NextMove next_move(::ros_c4msgs::msg::NextMove::_next_move_type arg)
  {
    msg_.next_move = std::move(arg);
    return std::move(msg_);
  }

private:
  ::ros_c4msgs::msg::NextMove msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::ros_c4msgs::msg::NextMove>()
{
  return ros_c4msgs::msg::builder::Init_NextMove_next_move();
}

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__BUILDER_HPP_
