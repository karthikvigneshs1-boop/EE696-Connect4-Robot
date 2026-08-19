// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from ros_c4msgs:msg/BoardState.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__MSG__DETAIL__BOARD_STATE__STRUCT_HPP_
#define ROS_C4MSGS__MSG__DETAIL__BOARD_STATE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__ros_c4msgs__msg__BoardState __attribute__((deprecated))
#else
# define DEPRECATED__ros_c4msgs__msg__BoardState __declspec(deprecated)
#endif

namespace ros_c4msgs
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct BoardState_
{
  using Type = BoardState_<ContainerAllocator>;

  explicit BoardState_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->player1 = 0ull;
      this->player2 = 0ull;
      std::fill<typename std::array<uint8_t, 7>::iterator, uint8_t>(this->heights.begin(), this->heights.end(), 0);
    }
  }

  explicit BoardState_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : heights(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->player1 = 0ull;
      this->player2 = 0ull;
      std::fill<typename std::array<uint8_t, 7>::iterator, uint8_t>(this->heights.begin(), this->heights.end(), 0);
    }
  }

  // field types and members
  using _player1_type =
    uint64_t;
  _player1_type player1;
  using _player2_type =
    uint64_t;
  _player2_type player2;
  using _heights_type =
    std::array<uint8_t, 7>;
  _heights_type heights;

  // setters for named parameter idiom
  Type & set__player1(
    const uint64_t & _arg)
  {
    this->player1 = _arg;
    return *this;
  }
  Type & set__player2(
    const uint64_t & _arg)
  {
    this->player2 = _arg;
    return *this;
  }
  Type & set__heights(
    const std::array<uint8_t, 7> & _arg)
  {
    this->heights = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    ros_c4msgs::msg::BoardState_<ContainerAllocator> *;
  using ConstRawPtr =
    const ros_c4msgs::msg::BoardState_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<ros_c4msgs::msg::BoardState_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<ros_c4msgs::msg::BoardState_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::msg::BoardState_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::msg::BoardState_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::msg::BoardState_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::msg::BoardState_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<ros_c4msgs::msg::BoardState_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<ros_c4msgs::msg::BoardState_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__ros_c4msgs__msg__BoardState
    std::shared_ptr<ros_c4msgs::msg::BoardState_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__ros_c4msgs__msg__BoardState
    std::shared_ptr<ros_c4msgs::msg::BoardState_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const BoardState_ & other) const
  {
    if (this->player1 != other.player1) {
      return false;
    }
    if (this->player2 != other.player2) {
      return false;
    }
    if (this->heights != other.heights) {
      return false;
    }
    return true;
  }
  bool operator!=(const BoardState_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct BoardState_

// alias to use template instance with default allocator
using BoardState =
  ros_c4msgs::msg::BoardState_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__MSG__DETAIL__BOARD_STATE__STRUCT_HPP_
