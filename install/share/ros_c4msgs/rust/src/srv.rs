#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};




// Corresponds to ros_c4msgs__srv__GetCounterLocation_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetCounterLocation_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub colour: std::string::String,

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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::GetCounterLocation_Request::default())
  }
}

impl rosidl_runtime_rs::Message for GetCounterLocation_Request {
  type RmwMsg = super::srv::rmw::GetCounterLocation_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        colour: msg.colour.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        colour: msg.colour.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      colour: msg.colour.to_string(),
    }
  }
}


// Corresponds to ros_c4msgs__srv__GetCounterLocation_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetCounterLocation_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub point: geometry_msgs::msg::Point,


    // This member is not documented.
    #[allow(missing_docs)]
    pub counter_found: bool,

}



impl Default for GetCounterLocation_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::GetCounterLocation_Response::default())
  }
}

impl rosidl_runtime_rs::Message for GetCounterLocation_Response {
  type RmwMsg = super::srv::rmw::GetCounterLocation_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        point: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.point)).into_owned(),
        counter_found: msg.counter_found,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        point: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.point)).into_owned(),
      counter_found: msg.counter_found,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      point: geometry_msgs::msg::Point::from_rmw_message(msg.point),
      counter_found: msg.counter_found,
    }
  }
}


// Corresponds to ros_c4msgs__srv__GetNextMove_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetNextMove_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub move_made: super::msg::MoveMade,

}



impl Default for GetNextMove_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::GetNextMove_Request::default())
  }
}

impl rosidl_runtime_rs::Message for GetNextMove_Request {
  type RmwMsg = super::srv::rmw::GetNextMove_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        move_made: super::msg::MoveMade::into_rmw_message(std::borrow::Cow::Owned(msg.move_made)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        move_made: super::msg::MoveMade::into_rmw_message(std::borrow::Cow::Borrowed(&msg.move_made)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      move_made: super::msg::MoveMade::from_rmw_message(msg.move_made),
    }
  }
}


// Corresponds to ros_c4msgs__srv__GetNextMove_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetNextMove_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub next_move: super::msg::NextMove,

}



impl Default for GetNextMove_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::GetNextMove_Response::default())
  }
}

impl rosidl_runtime_rs::Message for GetNextMove_Response {
  type RmwMsg = super::srv::rmw::GetNextMove_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        next_move: super::msg::NextMove::into_rmw_message(std::borrow::Cow::Owned(msg.next_move)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        next_move: super::msg::NextMove::into_rmw_message(std::borrow::Cow::Borrowed(&msg.next_move)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      next_move: super::msg::NextMove::from_rmw_message(msg.next_move),
    }
  }
}


// Corresponds to ros_c4msgs__srv__PlaceCounter_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PlaceCounter_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub next_move: super::msg::NextMove,

}



impl Default for PlaceCounter_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::PlaceCounter_Request::default())
  }
}

impl rosidl_runtime_rs::Message for PlaceCounter_Request {
  type RmwMsg = super::srv::rmw::PlaceCounter_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        next_move: super::msg::NextMove::into_rmw_message(std::borrow::Cow::Owned(msg.next_move)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        next_move: super::msg::NextMove::into_rmw_message(std::borrow::Cow::Borrowed(&msg.next_move)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      next_move: super::msg::NextMove::from_rmw_message(msg.next_move),
    }
  }
}


// Corresponds to ros_c4msgs__srv__PlaceCounter_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PlaceCounter_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,

}



impl Default for PlaceCounter_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::PlaceCounter_Response::default())
  }
}

impl rosidl_runtime_rs::Message for PlaceCounter_Response {
  type RmwMsg = super::srv::rmw::PlaceCounter_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
    }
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


