// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from ros_c4msgs:msg/MoveMade.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__MOVE_MADE__STRUCT_HPP_
#define ROS_C4MSGS__MSG__DETAIL__MOVE_MADE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'board_state'
#include "ros_c4msgs/msg/detail/board_state__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__ros_c4msgs__msg__MoveMade __attribute__((deprecated))
#else
# define DEPRECATED__ros_c4msgs__msg__MoveMade __declspec(deprecated)
#endif

namespace ros_c4msgs
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct MoveMade_
{
  using Type = MoveMade_<ContainerAllocator>;

  explicit MoveMade_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : board_state(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->move_made = "";
    }
  }

  explicit MoveMade_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : move_made(_alloc),
    board_state(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->move_made = "";
    }
  }

  // field types and members
  using _move_made_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _move_made_type move_made;
  using _board_state_type =
    ros_c4msgs::msg::BoardState_<ContainerAllocator>;
  _board_state_type board_state;

  // setters for named parameter idiom
  Type & set__move_made(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->move_made = _arg;
    return *this;
  }
  Type & set__board_state(
    const ros_c4msgs::msg::BoardState_<ContainerAllocator> & _arg)
  {
    this->board_state = _arg;
    return *this;
  }

  // constant declarations
  static const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> PLAYER1_MOVE;
  static const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> PLAYER2_MOVE;

  // pointer types
  using RawPtr =
    ros_c4msgs::msg::MoveMade_<ContainerAllocator> *;
  using ConstRawPtr =
    const ros_c4msgs::msg::MoveMade_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<ros_c4msgs::msg::MoveMade_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<ros_c4msgs::msg::MoveMade_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::msg::MoveMade_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::msg::MoveMade_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::msg::MoveMade_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::msg::MoveMade_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<ros_c4msgs::msg::MoveMade_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<ros_c4msgs::msg::MoveMade_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__ros_c4msgs__msg__MoveMade
    std::shared_ptr<ros_c4msgs::msg::MoveMade_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__ros_c4msgs__msg__MoveMade
    std::shared_ptr<ros_c4msgs::msg::MoveMade_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveMade_ & other) const
  {
    if (this->move_made != other.move_made) {
      return false;
    }
    if (this->board_state != other.board_state) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveMade_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveMade_

// alias to use template instance with default allocator
using MoveMade =
  ros_c4msgs::msg::MoveMade_<std::allocator<void>>;

// constant definitions
template<typename ContainerAllocator>
const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>
MoveMade_<ContainerAllocator>::PLAYER1_MOVE = "PLAYER1_MOVE";
template<typename ContainerAllocator>
const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>
MoveMade_<ContainerAllocator>::PLAYER2_MOVE = "PLAYER2_MOVE";

}  // namespace msg

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__MSG__DETAIL__MOVE_MADE__STRUCT_HPP_
