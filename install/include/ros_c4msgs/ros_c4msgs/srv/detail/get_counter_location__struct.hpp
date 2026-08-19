// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from ros_c4msgs:srv/GetCounterLocation.idl
// generated code does not contain a copyright notice

#ifndef ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__STRUCT_HPP_
#define ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__ros_c4msgs__srv__GetCounterLocation_Request __attribute__((deprecated))
#else
# define DEPRECATED__ros_c4msgs__srv__GetCounterLocation_Request __declspec(deprecated)
#endif

namespace ros_c4msgs
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct GetCounterLocation_Request_
{
  using Type = GetCounterLocation_Request_<ContainerAllocator>;

  explicit GetCounterLocation_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->colour = "";
    }
  }

  explicit GetCounterLocation_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : colour(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->colour = "";
    }
  }

  // field types and members
  using _colour_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _colour_type colour;

  // setters for named parameter idiom
  Type & set__colour(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->colour = _arg;
    return *this;
  }

  // constant declarations
  static const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> RED;
  static const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> YELLOW;

  // pointer types
  using RawPtr =
    ros_c4msgs::srv::GetCounterLocation_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const ros_c4msgs::srv::GetCounterLocation_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<ros_c4msgs::srv::GetCounterLocation_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<ros_c4msgs::srv::GetCounterLocation_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::srv::GetCounterLocation_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::srv::GetCounterLocation_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::srv::GetCounterLocation_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::srv::GetCounterLocation_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<ros_c4msgs::srv::GetCounterLocation_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<ros_c4msgs::srv::GetCounterLocation_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__ros_c4msgs__srv__GetCounterLocation_Request
    std::shared_ptr<ros_c4msgs::srv::GetCounterLocation_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__ros_c4msgs__srv__GetCounterLocation_Request
    std::shared_ptr<ros_c4msgs::srv::GetCounterLocation_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const GetCounterLocation_Request_ & other) const
  {
    if (this->colour != other.colour) {
      return false;
    }
    return true;
  }
  bool operator!=(const GetCounterLocation_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct GetCounterLocation_Request_

// alias to use template instance with default allocator
using GetCounterLocation_Request =
  ros_c4msgs::srv::GetCounterLocation_Request_<std::allocator<void>>;

// constant definitions
template<typename ContainerAllocator>
const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>
GetCounterLocation_Request_<ContainerAllocator>::RED = "red";
template<typename ContainerAllocator>
const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>
GetCounterLocation_Request_<ContainerAllocator>::YELLOW = "yellow";

}  // namespace srv

}  // namespace ros_c4msgs


// Include directives for member types
// Member 'point'
#include "geometry_msgs/msg/detail/point__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__ros_c4msgs__srv__GetCounterLocation_Response __attribute__((deprecated))
#else
# define DEPRECATED__ros_c4msgs__srv__GetCounterLocation_Response __declspec(deprecated)
#endif

namespace ros_c4msgs
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct GetCounterLocation_Response_
{
  using Type = GetCounterLocation_Response_<ContainerAllocator>;

  explicit GetCounterLocation_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : point(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->counter_found = false;
    }
  }

  explicit GetCounterLocation_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : point(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->counter_found = false;
    }
  }

  // field types and members
  using _point_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _point_type point;
  using _counter_found_type =
    bool;
  _counter_found_type counter_found;

  // setters for named parameter idiom
  Type & set__point(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->point = _arg;
    return *this;
  }
  Type & set__counter_found(
    const bool & _arg)
  {
    this->counter_found = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    ros_c4msgs::srv::GetCounterLocation_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const ros_c4msgs::srv::GetCounterLocation_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<ros_c4msgs::srv::GetCounterLocation_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<ros_c4msgs::srv::GetCounterLocation_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::srv::GetCounterLocation_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::srv::GetCounterLocation_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      ros_c4msgs::srv::GetCounterLocation_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<ros_c4msgs::srv::GetCounterLocation_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<ros_c4msgs::srv::GetCounterLocation_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<ros_c4msgs::srv::GetCounterLocation_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__ros_c4msgs__srv__GetCounterLocation_Response
    std::shared_ptr<ros_c4msgs::srv::GetCounterLocation_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__ros_c4msgs__srv__GetCounterLocation_Response
    std::shared_ptr<ros_c4msgs::srv::GetCounterLocation_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const GetCounterLocation_Response_ & other) const
  {
    if (this->point != other.point) {
      return false;
    }
    if (this->counter_found != other.counter_found) {
      return false;
    }
    return true;
  }
  bool operator!=(const GetCounterLocation_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct GetCounterLocation_Response_

// alias to use template instance with default allocator
using GetCounterLocation_Response =
  ros_c4msgs::srv::GetCounterLocation_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace ros_c4msgs

namespace ros_c4msgs
{

namespace srv
{

struct GetCounterLocation
{
  using Request = ros_c4msgs::srv::GetCounterLocation_Request;
  using Response = ros_c4msgs::srv::GetCounterLocation_Response;
};

}  // namespace srv

}  // namespace ros_c4msgs

#endif  // ROS_C4MSGS__SRV__DETAIL__GET_COUNTER_LOCATION__STRUCT_HPP_
