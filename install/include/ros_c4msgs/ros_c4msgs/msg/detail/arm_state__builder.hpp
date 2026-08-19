// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from ros_c4msgs:msg/ArmState.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__ARM_STATE__BUILDER_HPP_
#define ROS_C4MSGS__MSG__DETAIL__ARM_STATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "ros_c4msgs/msg/detail/arm_state__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace ros_c4msgs
{

namespace msg
{

namespace builder
{

class Init_ArmState_status
{
public:
  Init_ArmState_status()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::ros_c4msgs::msg::ArmState status(::ros_c4msgs::msg::ArmState::_status_type arg)
  {
    msg_.status = std::move(arg);
    return std::move(msg_);
  }

private:
  ::ros_c4msgs::msg::ArmState msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::ros_c4msgs::msg::ArmState>()
{
  return ros_c4msgs::msg::builder::Init_ArmState_status();
}

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__MSG__DETAIL__ARM_STATE__BUILDER_HPP_
