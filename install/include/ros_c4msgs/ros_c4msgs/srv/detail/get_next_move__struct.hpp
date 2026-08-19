// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from ros_c4msgs:srv/GetNextMove.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__SRV__DETAIL__GET_NEXT_MOVE__STRUCT_HPP_
#define ROS_C4MSGS__SRV__DETAIL__GET_NEXT_MOVE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'move_made'
#include "ros_c4msgs/msg/detail/move_made__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__ros_c4msgs__srv__GetNextMove_Request __attribute__((deprecated))
#else
# define DEPRECATED__ros_c4msgs__srv__GetNextMove_Request __declspec(deprecated)
#endif

namespace ros_c4msgs
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct GetNextMove_Request_
{
  using Type = GetNextMove_Request_<ContainerAllocator>;

  explicit GetNextMove_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : move_made(_init)
  {
    (void)_init;
  }

  explicit GetNextMove_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : move_made(_alloc, _init)
  {
    (void)_init;
  }

  // field types and members
  using _move_made_type =
    ros_c4msgs::msg::MoveMade_<ContainerAllocator>;
  _move_made_type move_made;

  // setters for named parameter idiom
  Type & set__move_made(
    const ros_c4msgs::msg::MoveMade_<ContainerAllocator> & _arg)
  {
    this->move_made = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    ros_c4msgs::srv::GetNextMove_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const ros_c4msgs::srv::GetNextMove_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<ros_c4msgs::srv::GetNextMove_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<ros_c4msgs::srv::GetNextMove_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::srv::GetNextMove_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::srv::GetNextMove_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::srv::GetNextMove_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::srv::GetNextMove_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<ros_c4msgs::srv::GetNextMove_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<ros_c4msgs::srv::GetNextMove_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__ros_c4msgs__srv__GetNextMove_Request
    std::shared_ptr<ros_c4msgs::srv::GetNextMove_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__ros_c4msgs__srv__GetNextMove_Request
    std::shared_ptr<ros_c4msgs::srv::GetNextMove_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const GetNextMove_Request_ & other) const
  {
    if (this->move_made != other.move_made) {
      return false;
    }
    return true;
  }
  bool operator!=(const GetNextMove_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct GetNextMove_Request_

// alias to use template instance with default allocator
using GetNextMove_Request =
  ros_c4msgs::srv::GetNextMove_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace ros_c4msgs


// Include directives for member types
// Member 'next_move'
#include "ros_c4msgs/msg/detail/next_move__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__ros_c4msgs__srv__GetNextMove_Response __attribute__((deprecated))
#else
# define DEPRECATED__ros_c4msgs__srv__GetNextMove_Response __declspec(deprecated)
#endif

namespace ros_c4msgs
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct GetNextMove_Response_
{
  using Type = GetNextMove_Response_<ContainerAllocator>;

  explicit GetNextMove_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : next_move(_init)
  {
    (void)_init;
  }

  explicit GetNextMove_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : next_move(_alloc, _init)
  {
    (void)_init;
  }

  // field types and members
  using _next_move_type =
    ros_c4msgs::msg::NextMove_<ContainerAllocator>;
  _next_move_type next_move;

  // setters for named parameter idiom
  Type & set__next_move(
    const ros_c4msgs::msg::NextMove_<ContainerAllocator> & _arg)
  {
    this->next_move = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    ros_c4msgs::srv::GetNextMove_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const ros_c4msgs::srv::GetNextMove_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<ros_c4msgs::srv::GetNextMove_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<ros_c4msgs::srv::GetNextMove_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::srv::GetNextMove_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::srv::GetNextMove_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::srv::GetNextMove_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::srv::GetNextMove_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<ros_c4msgs::srv::GetNextMove_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<ros_c4msgs::srv::GetNextMove_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__ros_c4msgs__srv__GetNextMove_Response
    std::shared_ptr<ros_c4msgs::srv::GetNextMove_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__ros_c4msgs__srv__GetNextMove_Response
    std::shared_ptr<ros_c4msgs::srv::GetNextMove_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const GetNextMove_Response_ & other) const
  {
    if (this->next_move != other.next_move) {
      return false;
    }
    return true;
  }
  bool operator!=(const GetNextMove_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct GetNextMove_Response_

// alias to use template instance with default allocator
using GetNextMove_Response =
  ros_c4msgs::srv::GetNextMove_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace ros_c4msgs

namespace ros_c4msgs
{

namespace srv
{

struct GetNextMove
{
  using Request = ros_c4msgs::srv::GetNextMove_Request;
  using Response = ros_c4msgs::srv::GetNextMove_Response;
};

}  // namespace srv

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__SRV__DETAIL__GET_NEXT_MOVE__STRUCT_HPP_
