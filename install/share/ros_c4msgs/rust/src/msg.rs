#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to ros_c4msgs__msg__ArmState

// This struct is not documented.
#[allow(missing_docs)]

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ArmState {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: std::string::String,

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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::ArmState::default())
  }
}

impl rosidl_runtime_rs::Message for ArmState {
  type RmwMsg = super::msg::rmw::ArmState;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        status: msg.status.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        status: msg.status.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      status: msg.status.to_string(),
    }
  }
}


// Corresponds to ros_c4msgs__msg__BoardState

// This struct is not documented.
#[allow(missing_docs)]

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::BoardState::default())
  }
}

impl rosidl_runtime_rs::Message for BoardState {
  type RmwMsg = super::msg::rmw::BoardState;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        player1: msg.player1,
        player2: msg.player2,
        heights: msg.heights,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      player1: msg.player1,
      player2: msg.player2,
        heights: msg.heights,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      player1: msg.player1,
      player2: msg.player2,
      heights: msg.heights,
    }
  }
}


// Corresponds to ros_c4msgs__msg__MoveMade

// This struct is not documented.
#[allow(missing_docs)]

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveMade {

    // This member is not documented.
    #[allow(missing_docs)]
    pub move_made: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub board_state: super::msg::BoardState,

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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::MoveMade::default())
  }
}

impl rosidl_runtime_rs::Message for MoveMade {
  type RmwMsg = super::msg::rmw::MoveMade;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        move_made: msg.move_made.as_str().into(),
        board_state: super::msg::BoardState::into_rmw_message(std::borrow::Cow::Owned(msg.board_state)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        move_made: msg.move_made.as_str().into(),
        board_state: super::msg::BoardState::into_rmw_message(std::borrow::Cow::Borrowed(&msg.board_state)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      move_made: msg.move_made.to_string(),
      board_state: super::msg::BoardState::from_rmw_message(msg.board_state),
    }
  }
}


// Corresponds to ros_c4msgs__msg__NextMove

// This struct is not documented.
#[allow(missing_docs)]

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct NextMove {

    // This member is not documented.
    #[allow(missing_docs)]
    pub next_move: u8,

}



impl Default for NextMove {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::NextMove::default())
  }
}

impl rosidl_runtime_rs::Message for NextMove {
  type RmwMsg = super::msg::rmw::NextMove;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        next_move: msg.next_move,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      next_move: msg.next_move,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      next_move: msg.next_move,
    }
  }
}


