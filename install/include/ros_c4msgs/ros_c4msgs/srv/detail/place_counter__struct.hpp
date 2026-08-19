// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from ros_c4msgs:srv/PlaceCounter.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__SRV__DETAIL__PLACE_COUNTER__STRUCT_HPP_
#define ROS_C4MSGS__SRV__DETAIL__PLACE_COUNTER__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'next_move'
#include "ros_c4msgs/msg/detail/next_move__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__ros_c4msgs__srv__PlaceCounter_Request __attribute__((deprecated))
#else
# define DEPRECATED__ros_c4msgs__srv__PlaceCounter_Request __declspec(deprecated)
#endif

namespace ros_c4msgs
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct PlaceCounter_Request_
{
  using Type = PlaceCounter_Request_<ContainerAllocator>;

  explicit PlaceCounter_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : next_move(_init)
  {
    (void)_init;
  }

  explicit PlaceCounter_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    ros_c4msgs::srv::PlaceCounter_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const ros_c4msgs::srv::PlaceCounter_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<ros_c4msgs::srv::PlaceCounter_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<ros_c4msgs::srv::PlaceCounter_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::srv::PlaceCounter_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::srv::PlaceCounter_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::srv::PlaceCounter_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::srv::PlaceCounter_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<ros_c4msgs::srv::PlaceCounter_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<ros_c4msgs::srv::PlaceCounter_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__ros_c4msgs__srv__PlaceCounter_Request
    std::shared_ptr<ros_c4msgs::srv::PlaceCounter_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__ros_c4msgs__srv__PlaceCounter_Request
    std::shared_ptr<ros_c4msgs::srv::PlaceCounter_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PlaceCounter_Request_ & other) const
  {
    if (this->next_move != other.next_move) {
      return false;
    }
    return true;
  }
  bool operator!=(const PlaceCounter_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PlaceCounter_Request_

// alias to use template instance with default allocator
using PlaceCounter_Request =
  ros_c4msgs::srv::PlaceCounter_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace ros_c4msgs


#ifndef _WIN32
# define DEPRECATED__ros_c4msgs__srv__PlaceCounter_Response __attribute__((deprecated))
#else
# define DEPRECATED__ros_c4msgs__srv__PlaceCounter_Response __declspec(deprecated)
#endif

namespace ros_c4msgs
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct PlaceCounter_Response_
{
  using Type = PlaceCounter_Response_<ContainerAllocator>;

  explicit PlaceCounter_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
    }
  }

  explicit PlaceCounter_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
    }
  }

  // field types and members
  using _success_type =
    bool;
  _success_type success;

  // setters for named parameter idiom
  Type & set__success(
    const bool & _arg)
  {
    this->success = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    ros_c4msgs::srv::PlaceCounter_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const ros_c4msgs::srv::PlaceCounter_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<ros_c4msgs::srv::PlaceCounter_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<ros_c4msgs::srv::PlaceCounter_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::srv::PlaceCounter_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::srv::PlaceCounter_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::srv::PlaceCounter_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::srv::PlaceCounter_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<ros_c4msgs::srv::PlaceCounter_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<ros_c4msgs::srv::PlaceCounter_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__ros_c4msgs__srv__PlaceCounter_Response
    std::shared_ptr<ros_c4msgs::srv::PlaceCounter_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__ros_c4msgs__srv__PlaceCounter_Response
    std::shared_ptr<ros_c4msgs::srv::PlaceCounter_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PlaceCounter_Response_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    return true;
  }
  bool operator!=(const PlaceCounter_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PlaceCounter_Response_

// alias to use template instance with default allocator
using PlaceCounter_Response =
  ros_c4msgs::srv::PlaceCounter_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace ros_c4msgs

namespace ros_c4msgs
{

namespace srv
{

struct PlaceCounter
{
  using Request = ros_c4msgs::srv::PlaceCounter_Request;
  using Response = ros_c4msgs::srv::PlaceCounter_Response;
};

}  // namespace srv

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__SRV__DETAIL__PLACE_COUNTER__STRUCT_HPP_
