#!/usr/bin/env python3
"""
next_move.py
MCTS-based AI engine for Connect Four.
Uses Monte Carlo Tree Search with configurable difficulty
(number of rollout iterations) to select the best column.

Author: Karthik Vignesh Senthilnathan (25254604)
"""

import json
import random
import rclpy
from rclpy.node import Node
from ros_c4msgs.msg import MoveMade, NextMove, BoardState
from ros_c4msgs.srv import GetNextMove
from std_msgs.msg import String


class Connect4MCTS:
    """Bitboard-based Connect Four state for MCTS simulations."""

    def __init__(self, red_bb, yellow_bb, heights):
        self.red = red_bb
        self.yellow = yellow_bb
        self.heights = list(heights)

    def get_valid_moves(self):
        moves = []
        TOP = 0b1000000_1000000_1000000_1000000_1000000_1000000_1000000
        for col in range(7):
            if (TOP & (1 << self.heights[col])) == 0:
                moves.append(col)
        return moves

    def is_win(self, bitboard):
        for direction in [1, 7, 6, 8]:
            temp_bb = bitboard & (bitboard >> direction)
            if (temp_bb & (temp_bb >> (2 * direction))) != 0:
                return True
        return False

    def make_move(self, col, player):
        move_bit = 1 << self.heights[col]
        self.heights[col] += 1
        if player == 1:
            self.red |= move_bit
        else:
            self.yellow |= move_bit

    def clone(self):
        return Connect4MCTS(self.red, self.yellow, self.heights)


def calculate_best_move(red_bb, yellow_bb, heights, difficulty=3):
    """Run MCTS to pick the best column for the robot (player 2 / yellow)."""
    if difficulty == 1:
        iterations = 25
    elif difficulty == 2:
        iterations = 150
    else:
        iterations = 1500

    board = Connect4MCTS(red_bb, yellow_bb, heights)
    valid_moves = board.get_valid_moves()
    if not valid_moves:
        return 0
    if len(valid_moves) == 1:
        return valid_moves[0]

    # Check for immediate win or block
    for col in valid_moves:
        test = board.clone()
        test.make_move(col, 2)
        if test.is_win(test.yellow):
            return col
    for col in valid_moves:
        test = board.clone()
        test.make_move(col, 1)
        if test.is_win(test.red):
            return col

    # Run random rollouts for each candidate move
    scores = {m: 0 for m in valid_moves}
    for col in valid_moves:
        num_sims = max(1, iterations // len(valid_moves))
        for _ in range(num_sims):
            sim = board.clone()
            sim.make_move(col, 2)
            curr_player = 1
            moves_count = 0
            while moves_count < 42:
                if sim.is_win(sim.yellow):
                    scores[col] += 1
                    break
                if sim.is_win(sim.red):
                    scores[col] -= 1
                    break
                av_moves = sim.get_valid_moves()
                if not av_moves:
                    break
                sim.make_move(random.choice(av_moves), curr_player)
                curr_player = 3 - curr_player
                moves_count += 1

    best_col = max(scores, key=scores.get)
    return best_col


class NextMoveService(Node):
    def __init__(self):
        super().__init__("next_move_service")
        self.declare_parameter("difficulty", 2)
        self.current_difficulty = 2

        self.config_sub = self.create_subscription(
            String, "/c4/game_config", self.config_cb, 10
        )
        self.srv = self.create_service(
            GetNextMove, "/c4/get_next_move", self.get_next_move_cb
        )
        self.get_logger().info("Next move service ready")

    def config_cb(self, msg):
        """Update difficulty from GUI config."""
        try:
            data = json.loads(msg.data)
            self.current_difficulty = data.get("difficulty", 2)
            self.get_logger().info(f"Difficulty set to {self.current_difficulty}")
        except Exception:
            pass

    def get_next_move_cb(self, request, response):
        self.get_logger().info("Move request received")
        board_state = request.move_made.board_state
        difficulty = self.current_difficulty

        # Validate and fix heights if needed
        raw_heights = list(board_state.heights)
        heights = []
        for col in range(7):
            base = col * 7
            h = raw_heights[col] if len(raw_heights) == 7 else base
            if h < base or h > base + 6:
                col_mask = 0b111111 << base
                occupied = (board_state.player1 | board_state.player2) & col_mask
                count = bin((occupied >> base) & 0b111111).count('1')
                h = base + count
            heights.append(h)

        best_col = calculate_best_move(
            red_bb=board_state.player1,
            yellow_bb=board_state.player2,
            heights=heights,
            difficulty=difficulty
        )

        self.get_logger().info(f"Difficulty {difficulty} — chose column {best_col}")
        response.next_move.next_move = best_col
        return response


def main(args=None):
    rclpy.init(args=args)
    node = NextMoveService()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
