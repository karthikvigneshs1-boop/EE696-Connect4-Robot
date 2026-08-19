// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from ros_c4msgs:msg/NextMove.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__STRUCT_HPP_
#define ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__ros_c4msgs__msg__NextMove __attribute__((deprecated))
#else
# define DEPRECATED__ros_c4msgs__msg__NextMove __declspec(deprecated)
#endif

namespace ros_c4msgs
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct NextMove_
{
  using Type = NextMove_<ContainerAllocator>;

  explicit NextMove_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->next_move = 0;
    }
  }

  explicit NextMove_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->next_move = 0;
    }
  }

  // field types and members
  using _next_move_type =
    uint8_t;
  _next_move_type next_move;

  // setters for named parameter idiom
  Type & set__next_move(
    const uint8_t & _arg)
  {
    this->next_move = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    ros_c4msgs::msg::NextMove_<ContainerAllocator> *;
  using ConstRawPtr =
    const ros_c4msgs::msg::NextMove_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<ros_c4msgs::msg::NextMove_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<ros_c4msgs::msg::NextMove_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::msg::NextMove_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::msg::NextMove_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::msg::NextMove_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::msg::NextMove_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<ros_c4msgs::msg::NextMove_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<ros_c4msgs::msg::NextMove_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__ros_c4msgs__msg__NextMove
    std::shared_ptr<ros_c4msgs::msg::NextMove_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__ros_c4msgs__msg__NextMove
    std::shared_ptr<ros_c4msgs::msg::NextMove_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const NextMove_ & other) const
  {
    if (this->next_move != other.next_move) {
      return false;
    }
    return true;
  }
  bool operator!=(const NextMove_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct NextMove_

// alias to use template instance with default allocator
using NextMove =
  ros_c4msgs::msg::NextMove_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__MSG__DETAIL__NEXT_MOVE__STRUCT_HPP_
