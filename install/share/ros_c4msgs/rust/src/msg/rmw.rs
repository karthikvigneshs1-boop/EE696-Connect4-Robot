#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__msg__ArmState() -> *const std::ffi::c_void;
}

#[link(name = "ros_c4msgs__rosidl_generator_c")]
extern "C" {
    fn ros_c4msgs__msg__ArmState__init(msg: *mut ArmState) -> bool;
    fn ros_c4msgs__msg__ArmState__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ArmState>, size: usize) -> bool;
    fn ros_c4msgs__msg__ArmState__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ArmState>);
    fn ros_c4msgs__msg__ArmState__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ArmState>, out_seq: *mut rosidl_runtime_rs::Sequence<ArmState>) -> bool;
}

// Corresponds to ros_c4msgs__msg__ArmState
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ArmState {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: rosidl_runtime_rs::String,

}

impl ArmState {

    // This constant is not documented.
    #[allow(missing_docs)]
    pub const ACTIVE: &'static str = "ACTIVE";


    // This constant is not documented.
    #[allow(missing_docs)]
    pub const IDLE: &'static str = "IDLE";

}


impl Default for ArmState {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !ros_c4msgs__msg__ArmState__init(&mut msg as *mut _) {
        panic!("Call to ros_c4msgs__msg__ArmState__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ArmState {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__msg__ArmState__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__msg__ArmState__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__msg__ArmState__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ArmState {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ArmState where Self: Sized {
  const TYPE_NAME: &'static str = "ros_c4msgs/msg/ArmState";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__msg__ArmState() }
  }
}


#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__msg__BoardState() -> *const std::ffi::c_void;
}

#[link(name = "ros_c4msgs__rosidl_generator_c")]
extern "C" {
    fn ros_c4msgs__msg__BoardState__init(msg: *mut BoardState) -> bool;
    fn ros_c4msgs__msg__BoardState__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<BoardState>, size: usize) -> bool;
    fn ros_c4msgs__msg__BoardState__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<BoardState>);
    fn ros_c4msgs__msg__BoardState__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<BoardState>, out_seq: *mut rosidl_runtime_rs::Sequence<BoardState>) -> bool;
}

// Corresponds to ros_c4msgs__msg__BoardState
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct BoardState {

    // This member is not documented.
    #[allow(missing_docs)]
    pub player1: u64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub player2: u64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub heights: [u8; 7],

}



impl Default for BoardState {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !ros_c4msgs__msg__BoardState__init(&mut msg as *mut _) {
        panic!("Call to ros_c4msgs__msg__BoardState__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for BoardState {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__msg__BoardState__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__msg__BoardState__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__msg__BoardState__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for BoardState {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for BoardState where Self: Sized {
  const TYPE_NAME: &'static str = "ros_c4msgs/msg/BoardState";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__msg__BoardState() }
  }
}


#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__msg__MoveMade() -> *const std::ffi::c_void;
}

#[link(name = "ros_c4msgs__rosidl_generator_c")]
extern "C" {
    fn ros_c4msgs__msg__MoveMade__init(msg: *mut MoveMade) -> bool;
    fn ros_c4msgs__msg__MoveMade__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveMade>, size: usize) -> bool;
    fn ros_c4msgs__msg__MoveMade__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveMade>);
    fn ros_c4msgs__msg__MoveMade__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveMade>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveMade>) -> bool;
}

// Corresponds to ros_c4msgs__msg__MoveMade
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveMade {

    // This member is not documented.
    #[allow(missing_docs)]
    pub move_made: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub board_state: super::super::msg::rmw::BoardState,

}

impl MoveMade {

    // This constant is not documented.
    #[allow(missing_docs)]
    pub const PLAYER1_MOVE: &'static str = "PLAYER1_MOVE";


    // This constant is not documented.
    #[allow(missing_docs)]
    pub const PLAYER2_MOVE: &'static str = "PLAYER2_MOVE";

}


impl Default for MoveMade {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !ros_c4msgs__msg__MoveMade__init(&mut msg as *mut _) {
        panic!("Call to ros_c4msgs__msg__MoveMade__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveMade {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__msg__MoveMade__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__msg__MoveMade__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__msg__MoveMade__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveMade {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveMade where Self: Sized {
  const TYPE_NAME: &'static str = "ros_c4msgs/msg/MoveMade";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__msg__MoveMade() }
  }
}


#[link(name = "ros_c4msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__msg__NextMove() -> *const std::ffi::c_void;
}

#[link(name = "ros_c4msgs__rosidl_generator_c")]
extern "C" {
    fn ros_c4msgs__msg__NextMove__init(msg: *mut NextMove) -> bool;
    fn ros_c4msgs__msg__NextMove__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<NextMove>, size: usize) -> bool;
    fn ros_c4msgs__msg__NextMove__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<NextMove>);
    fn ros_c4msgs__msg__NextMove__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<NextMove>, out_seq: *mut rosidl_runtime_rs::Sequence<NextMove>) -> bool;
}

// Corresponds to ros_c4msgs__msg__NextMove
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct NextMove {

    // This member is not documented.
    #[allow(missing_docs)]
    pub next_move: u8,

}



impl Default for NextMove {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !ros_c4msgs__msg__NextMove__init(&mut msg as *mut _) {
        panic!("Call to ros_c4msgs__msg__NextMove__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for NextMove {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__msg__NextMove__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__msg__NextMove__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { ros_c4msgs__msg__NextMove__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for NextMove {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for NextMove where Self: Sized {
  const TYPE_NAME: &'static str = "ros_c4msgs/msg/NextMove";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__ros_c4msgs__msg__NextMove() }
  }
}


