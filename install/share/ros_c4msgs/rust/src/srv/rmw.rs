#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__srv__GetCounterLocation_Request() -> *const std::ffi::c_void;
}

#[link(name = "ros_c4msgs__rosidl_generator_c")]
extern "C" {
    fn ros_c4msgs__srv__GetCounterLocation_Request__init(msg: *mut GetCounterLocation_Request) -> bool;
    fn ros_c4msgs__srv__GetCounterLocation_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<GetCounterLocation_Request>, size: usize) -> bool;
    fn ros_c4msgs__srv__GetCounterLocation_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<GetCounterLocation_Request>);
    fn ros_c4msgs__srv__GetCounterLocation_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<GetCounterLocation_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<GetCounterLocation_Request>) -> bool;
}

// Corresponds to ros_c4msgs__srv__GetCounterLocation_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetCounterLocation_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub colour: rosidl_runtime_rs::String,

}

impl GetCounterLocation_Request {

    // This constant is not documented.
    #[allow(missing_docs)]
    pub const RED: &'static str = "red";


    // This constant is not documented.
    #[allow(missing_docs)]
    pub const YELLOW: &'static str = "yellow";

}


impl Default for GetCounterLocation_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !ros_c4msgs__srv__GetCounterLocation_Request__init(&mut msg as *mut _) {
        panic!("Call to ros_c4msgs__srv__GetCounterLocation_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for GetCounterLocation_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__GetCounterLocation_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__GetCounterLocation_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__GetCounterLocation_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for GetCounterLocation_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for GetCounterLocation_Request where Self: Sized {
  const TYPE_NAME: &'static str = "ros_c4msgs/srv/GetCounterLocation_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__srv__GetCounterLocation_Request() }
  }
}


#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__srv__GetCounterLocation_Response() -> *const std::ffi::c_void;
}

#[link(name = "ros_c4msgs__rosidl_generator_c")]
extern "C" {
    fn ros_c4msgs__srv__GetCounterLocation_Response__init(msg: *mut GetCounterLocation_Response) -> bool;
    fn ros_c4msgs__srv__GetCounterLocation_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<GetCounterLocation_Response>, size: usize) -> bool;
    fn ros_c4msgs__srv__GetCounterLocation_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<GetCounterLocation_Response>);
    fn ros_c4msgs__srv__GetCounterLocation_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<GetCounterLocation_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<GetCounterLocation_Response>) -> bool;
}

// Corresponds to ros_c4msgs__srv__GetCounterLocation_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetCounterLocation_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub point: geometry_msgs::msg::rmw::Point,


    // This member is not documented.
    #[allow(missing_docs)]
    pub counter_found: bool,

}



impl Default for GetCounterLocation_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !ros_c4msgs__srv__GetCounterLocation_Response__init(&mut msg as *mut _) {
        panic!("Call to ros_c4msgs__srv__GetCounterLocation_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for GetCounterLocation_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__GetCounterLocation_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__GetCounterLocation_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__GetCounterLocation_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for GetCounterLocation_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for GetCounterLocation_Response where Self: Sized {
  const TYPE_NAME: &'static str = "ros_c4msgs/srv/GetCounterLocation_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__srv__GetCounterLocation_Response() }
  }
}


#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__srv__GetNextMove_Request() -> *const std::ffi::c_void;
}

#[link(name = "ros_c4msgs__rosidl_generator_c")]
extern "C" {
    fn ros_c4msgs__srv__GetNextMove_Request__init(msg: *mut GetNextMove_Request) -> bool;
    fn ros_c4msgs__srv__GetNextMove_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<GetNextMove_Request>, size: usize) -> bool;
    fn ros_c4msgs__srv__GetNextMove_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<GetNextMove_Request>);
    fn ros_c4msgs__srv__GetNextMove_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<GetNextMove_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<GetNextMove_Request>) -> bool;
}

// Corresponds to ros_c4msgs__srv__GetNextMove_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetNextMove_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub move_made: super::super::msg::rmw::MoveMade,

}



impl Default for GetNextMove_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !ros_c4msgs__srv__GetNextMove_Request__init(&mut msg as *mut _) {
        panic!("Call to ros_c4msgs__srv__GetNextMove_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for GetNextMove_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__GetNextMove_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__GetNextMove_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__GetNextMove_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for GetNextMove_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for GetNextMove_Request where Self: Sized {
  const TYPE_NAME: &'static str = "ros_c4msgs/srv/GetNextMove_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__srv__GetNextMove_Request() }
  }
}


#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__srv__GetNextMove_Response() -> *const std::ffi::c_void;
}

#[link(name = "ros_c4msgs__rosidl_generator_c")]
extern "C" {
    fn ros_c4msgs__srv__GetNextMove_Response__init(msg: *mut GetNextMove_Response) -> bool;
    fn ros_c4msgs__srv__GetNextMove_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<GetNextMove_Response>, size: usize) -> bool;
    fn ros_c4msgs__srv__GetNextMove_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<GetNextMove_Response>);
    fn ros_c4msgs__srv__GetNextMove_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<GetNextMove_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<GetNextMove_Response>) -> bool;
}

// Corresponds to ros_c4msgs__srv__GetNextMove_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetNextMove_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub next_move: super::super::msg::rmw::NextMove,

}



impl Default for GetNextMove_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !ros_c4msgs__srv__GetNextMove_Response__init(&mut msg as *mut _) {
        panic!("Call to ros_c4msgs__srv__GetNextMove_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for GetNextMove_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__GetNextMove_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__GetNextMove_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__GetNextMove_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for GetNextMove_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for GetNextMove_Response where Self: Sized {
  const TYPE_NAME: &'static str = "ros_c4msgs/srv/GetNextMove_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__srv__GetNextMove_Response() }
  }
}


#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__srv__PlaceCounter_Request() -> *const std::ffi::c_void;
}

#[link(name = "ros_c4msgs__rosidl_generator_c")]
extern "C" {
    fn ros_c4msgs__srv__PlaceCounter_Request__init(msg: *mut PlaceCounter_Request) -> bool;
    fn ros_c4msgs__srv__PlaceCounter_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PlaceCounter_Request>, size: usize) -> bool;
    fn ros_c4msgs__srv__PlaceCounter_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PlaceCounter_Request>);
    fn ros_c4msgs__srv__PlaceCounter_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PlaceCounter_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<PlaceCounter_Request>) -> bool;
}

// Corresponds to ros_c4msgs__srv__PlaceCounter_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PlaceCounter_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub next_move: super::super::msg::rmw::NextMove,

}



impl Default for PlaceCounter_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !ros_c4msgs__srv__PlaceCounter_Request__init(&mut msg as *mut _) {
        panic!("Call to ros_c4msgs__srv__PlaceCounter_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PlaceCounter_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__PlaceCounter_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__PlaceCounter_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__PlaceCounter_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PlaceCounter_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PlaceCounter_Request where Self: Sized {
  const TYPE_NAME: &'static str = "ros_c4msgs/srv/PlaceCounter_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__srv__PlaceCounter_Request() }
  }
}


#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__srv__PlaceCounter_Response() -> *const std::ffi::c_void;
}

#[link(name = "ros_c4msgs__rosidl_generator_c")]
extern "C" {
    fn ros_c4msgs__srv__PlaceCounter_Response__init(msg: *mut PlaceCounter_Response) -> bool;
    fn ros_c4msgs__srv__PlaceCounter_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PlaceCounter_Response>, size: usize) -> bool;
    fn ros_c4msgs__srv__PlaceCounter_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PlaceCounter_Response>);
    fn ros_c4msgs__srv__PlaceCounter_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PlaceCounter_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<PlaceCounter_Response>) -> bool;
}

// Corresponds to ros_c4msgs__srv__PlaceCounter_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PlaceCounter_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,

}



impl Default for PlaceCounter_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !ros_c4msgs__srv__PlaceCounter_Response__init(&mut msg as *mut _) {
        panic!("Call to ros_c4msgs__srv__PlaceCounter_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PlaceCounter_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__PlaceCounter_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__PlaceCounter_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__srv__PlaceCounter_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PlaceCounter_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PlaceCounter_Response where Self: Sized {
  const TYPE_NAME: &'static str = "ros_c4msgs/srv/PlaceCounter_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__srv__PlaceCounter_Response() }
  }
}






#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__ros_c4msgs__srv__GetCounterLocation() -> *const std::ffi::c_void;
}

// Corresponds to ros_c4msgs__srv__GetCounterLocation
#[allow(missing_docs, non_camel_case_types)]
pub struct GetCounterLocation;

impl rosidl_runtime_rs::Service for GetCounterLocation {
    type Request = GetCounterLocation_Request;
    type Response = GetCounterLocation_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__ros_c4msgs__srv__GetCounterLocation() }
    }
}




#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__ros_c4msgs__srv__GetNextMove() -> *const std::ffi::c_void;
}

// Corresponds to ros_c4msgs__srv__GetNextMove
#[allow(missing_docs, non_camel_case_types)]
pub struct GetNextMove;

impl rosidl_runtime_rs::Service for GetNextMove {
    type Request = GetNextMove_Request;
    type Response = GetNextMove_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__ros_c4msgs__srv__GetNextMove() }
    }
}




#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__ros_c4msgs__srv__PlaceCounter() -> *const std::ffi::c_void;
}

// Corresponds to ros_c4msgs__srv__PlaceCounter
#[allow(missing_docs, non_camel_case_types)]
pub struct PlaceCounter;

impl rosidl_runtime_rs::Service for PlaceCounter {
    type Request = PlaceCounter_Request;
    type Response = PlaceCounter_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__ros_c4msgs__srv__PlaceCounter() }
    }
}


