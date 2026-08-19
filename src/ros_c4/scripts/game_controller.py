#!/usr/bin/env python3
"""
game_controller.py
Connect Four game controller node — manages turn order, game state,
and coordinates between the vision system, AI engine, and robot arm.

Author: Karthik Vignesh Senthilnathan (25254604)
"""

import json
import rclpy
from rclpy.node import Node
from ros_c4msgs.msg import MoveMade, BoardState
from ros_c4msgs.srv import GetNextMove, PlaceCounter
from std_msgs.msg import Empty, String


class C4GameController(Node):
    def __init__(self):
        super().__init__("c4_game_controller")

        self.declare_parameter("order", "human_first")
        self.declare_parameter("robot_colour", "red")
        self.declare_parameter("difficulty", 1)
        self.declare_parameter("game_type", "human_v_robot")

        # Subscriptions
        self.board_state_sub = self.create_subscription(
            BoardState, "/c4/board_state", self.board_state_cb, 10
        )
        self.reset_sub = self.create_subscription(
            Empty, "/c4/reset_all", self.reset_state_cb, 1
        )
        self.move_made_sub = self.create_subscription(
            MoveMade, "/c4/move_made", self.move_made_cb, 1
        )
        self.start_game_sub = self.create_subscription(
            Empty, "/c4/start_game", self.start_game_cb, 1
        )
        self.game_config_sub = self.create_subscription(
            String, "/c4/game_config", self.game_config_cb, 10
        )

        # Publishers
        self.game_state_pub = self.create_publisher(String, "/c4/game_state", 1)

        # Service clients
        self.next_move_cli = self.create_client(GetNextMove, "/c4/get_next_move")
        self.place_counter_cli = self.create_client(PlaceCounter, "/c4/place_counter")

        # Game state
        self.game_state = "standby"
        self.moves_made = 0
        self.order = "human_first"
        self.robot_colour = "yellow"
        self.human_colour = "red"
        self.difficulty = 1
        self.game_type = "human_v_robot"
        self.robot_is_moving = False
        self.current_turn = "human"

        self.get_logger().info("Game controller node ready")
        self.create_timer(1.0, self.publish_game_state)

    def publish_game_state(self):
        msg = String()
        msg.data = self.game_state
        self.game_state_pub.publish(msg)

    def game_config_cb(self, msg):
        """Receive game settings from the GUI before the game starts."""
        try:
            data = json.loads(msg.data)
            self.order = data.get("first_move", data.get("order", "human_first"))
            self.robot_colour = data.get("robot_colour", "yellow")
            self.human_colour = data.get("human_colour", "red")
            self.difficulty = data.get("difficulty", 1)
            self.game_type = data.get("game_type", "human_v_robot")
            self.get_logger().info(
                f"Config received — order: {self.order}, "
                f"robot: {self.robot_colour}, difficulty: {self.difficulty}"
            )
        except Exception as e:
            self.get_logger().error(f"Failed to parse game config: {e}")

    def start_game_cb(self, msg):
        """Start a new game with the current configuration."""
        self.get_logger().info("Start game signal received")
        self.game_state = "playing"
        self.moves_made = 0
        self.robot_is_moving = False
        self.publish_game_state()
        self.get_logger().info(
            f"Game started — order: {self.order}, "
            f"robot colour: {self.robot_colour}, difficulty: {self.difficulty}"
        )

        if self.order == "robot_first":
            self.current_turn = "robot"
            self.get_logger().info("Robot goes first, requesting initial move")
            init_move = MoveMade()
            init_move.board_state.player1 = 0
            init_move.board_state.player2 = 0
            init_move.board_state.heights = [0, 7, 14, 21, 28, 35, 42]
            init_move.move_made = MoveMade.PLAYER2_MOVE
            self.request_robot_move(init_move)
        else:
            self.current_turn = "human"
            self.get_logger().info("Human goes first, waiting for move")

    def reset_state_cb(self, msg):
        self.get_logger().info("Reset — going to standby")
        self.game_state = "standby"
        self.robot_is_moving = False
        self.current_turn = "human"
        self.publish_game_state()

    def board_state_cb(self, msg):
        pass

    def move_made_cb(self, msg):
        """Handle a new move detected by the vision system."""
        if self.game_state != "playing":
            return

        if self.robot_is_moving:
            return

        # Only accept moves during the human's turn
        if self.current_turn != "human":
            return

        self.moves_made += 1
        self.get_logger().info(f"Human move detected (type {msg.move_made})")
        self.check_board_state(msg.board_state)

        if self.game_state == "playing":
            self.current_turn = "robot"
            self.get_logger().info("Human turn done, triggering robot move")
            self.request_robot_move(msg)

    def request_robot_move(self, move_made_msg):
        if not self.next_move_cli.wait_for_service(timeout_sec=2.0):
            self.get_logger().error("GetNextMove service unavailable")
            self.current_turn = "human"
            return

        self.robot_is_moving = True
        req = GetNextMove.Request()
        req.move_made = move_made_msg
        future = self.next_move_cli.call_async(req)
        future.add_done_callback(self.on_next_move_response)

    def on_next_move_response(self, future):
        try:
            res = future.result()
            next_col = res.next_move.next_move
            self.get_logger().info(f"AI chose column {next_col}, placing counter")

            if not self.place_counter_cli.wait_for_service(timeout_sec=2.0):
                self.get_logger().error("PlaceCounter service unavailable")
                self.robot_is_moving = False
                self.current_turn = "human"
                return

            req = PlaceCounter.Request()
            req.next_move.next_move = next_col
            place_future = self.place_counter_cli.call_async(req)
            place_future.add_done_callback(self.on_place_counter_response)
        except Exception as e:
            self.get_logger().error(f"Failed to get next move: {e}")
            self.robot_is_moving = False
            self.current_turn = "human"

    def on_place_counter_response(self, future):
        try:
            res = future.result()
            if res.success:
                self.get_logger().info("Robot move done, waiting for human")
            else:
                self.get_logger().warn("Counter placement failed")
        except Exception as e:
            self.get_logger().error(f"Failed to place counter: {e}")
        finally:
            self.robot_is_moving = False
            self.current_turn = "human"

    def check_board_state(self, board_state):
        """Check the board for a win condition using bitboard operations."""
        player1 = board_state.player1
        player2 = board_state.player2

        def is_win(bitboard):
            for direction in [1, 7, 6, 8]:
                temp_bb = bitboard & (bitboard >> direction)
                if (temp_bb & (temp_bb >> (2 * direction))) != 0:
                    return True
            return False

        if is_win(player1):
            self.get_logger().info("Red wins!")
            self.game_state_pub.publish(String(data="Red Wins"))
            self.game_state = "player1_win"
        elif is_win(player2):
            self.get_logger().info("Yellow wins!")
            self.game_state_pub.publish(String(data="Yellow Wins"))
            self.game_state = "player2_win"
        else:
            self.game_state_pub.publish(String(data="Game in progress"))
            self.game_state = "playing"


def main(args=None):
    rclpy.init(args=args)
    controller = C4GameController()
    rclpy.spin(controller)
    controller.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
