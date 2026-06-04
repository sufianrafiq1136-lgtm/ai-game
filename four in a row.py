#!/usr/bin/env python3
"""
Connect Four (4-in-a-row) terminal game with Minimax + Alpha-Beta pruning AI.

Controls:
 - You play against the computer (AI).
 - Enter a column number (0-6) to drop your piece.

Features:
 - 6 rows x 7 columns standard board
 - Minimax search with alpha-beta pruning
 - Heuristic evaluation of board positions
 - Option to choose who starts and AI search depth

"""

import math
import random
import sys
from copy import deepcopy

ROWS = 6
COLS = 7
PLAYER_PIECE = 1
AI_PIECE = 2
EMPTY = 0
WINDOW_LENGTH = 4


def create_board():
    return [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]


def print_board(board):
    # Print stylized board with borders and X/O symbols
    symbols = {EMPTY: ' ', PLAYER_PIECE: 'X', AI_PIECE: 'O'}
    print("\n   " + "   ".join(map(str, range(COLS))))
    print("+" + "---+" * COLS)
    for r in range(ROWS):
        row_str = "|" + "|".join(f" {symbols[board[r][c]]} " for c in range(COLS)) + "|"
        print(row_str)
        print("+" + "---+" * COLS)
    print()


def drop_piece(board, row, col, piece):
    board[row][col] = piece


def is_valid_location(board, col):
    return board[0][col] == EMPTY


def get_next_open_row(board, col):
    for r in range(ROWS - 1, -1, -1):
        if board[r][col] == EMPTY:
            return r
    return None


def winning_move(board, piece):
    # Check horizontal
    for r in range(ROWS):
        for c in range(COLS - 3):
            if all(board[r][c + i] == piece for i in range(4)):
                return True

    # Check vertical
    for c in range(COLS):
        for r in range(ROWS - 3):
            if all(board[r + i][c] == piece for i in range(4)):
                return True

    # Check positively sloped diagonals
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if all(board[r + i][c + i] == piece for i in range(4)):
                return True

    # Check negatively sloped diagonals
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if all(board[r - i][c + i] == piece for i in range(4)):
                return True

    return False


def evaluate_window(window, piece):
    score = 0
    opp_piece = PLAYER_PIECE if piece == AI_PIECE else AI_PIECE

    if window.count(piece) == 4:
        score += 100
    elif window.count(piece) == 3 and window.count(EMPTY) == 1:
        score += 5
    elif window.count(piece) == 2 and window.count(EMPTY) == 2:
        score += 2

    if window.count(opp_piece) == 3 and window.count(EMPTY) == 1:
        score -= 4

    return score


def score_position(board, piece):
    # Score center column
    score = 0
    center_array = [board[r][COLS // 2] for r in range(ROWS)]
    center_count = center_array.count(piece)
    score += center_count * 3

    # Score horizontal
    for r in range(ROWS):
        row_array = [board[r][c] for c in range(COLS)]
        for c in range(COLS - 3):
            window = row_array[c:c + WINDOW_LENGTH]
            score += evaluate_window(window, piece)

    # Score vertical
    for c in range(COLS):
        col_array = [board[r][c] for r in range(ROWS)]
        for r in range(ROWS - 3):
            window = col_array[r:r + WINDOW_LENGTH]
            score += evaluate_window(window, piece)

    # Score positive sloped diagonal
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            window = [board[r + i][c + i] for i in range(WINDOW_LENGTH)]
            score += evaluate_window(window, piece)

    # Score negative sloped diagonal
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            window = [board[r + 3 - i][c + i] for i in range(WINDOW_LENGTH)]
            score += evaluate_window(window, piece)

    return score


def is_terminal_node(board):
    return winning_move(board, PLAYER_PIECE) or winning_move(board, AI_PIECE) or len(get_valid_locations(board)) == 0


def get_valid_locations(board):
    return [c for c in range(COLS) if is_valid_location(board, c)]


def minimax(board, depth, alpha, beta, maximizingPlayer):
    valid_locations = get_valid_locations(board)
    terminal = is_terminal_node(board)
    if depth == 0 or terminal:
        if terminal:
            if winning_move(board, AI_PIECE):
                return (None, math.inf)
            elif winning_move(board, PLAYER_PIECE):
                return (None, -math.inf)
            else:  # Game is over, no more valid moves
                return (None, 0)
        else:  # Depth is zero
            return (None, score_position(board, AI_PIECE))

    if maximizingPlayer:
        value = -math.inf
        best_col = random.choice(valid_locations)
        # move ordering: try center first for better pruning
        ordered_moves = sorted(valid_locations, key=lambda x: abs(x - COLS // 2))
        for col in ordered_moves:
            row = get_next_open_row(board, col)
            if row is None:
                continue
            b_copy = deepcopy(board)
            drop_piece(b_copy, row, col, AI_PIECE)
            new_score = minimax(b_copy, depth - 1, alpha, beta, False)[1]
            if new_score > value:
                value = new_score
                best_col = col
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return best_col, value

    else:  # Minimizing player
        value = math.inf
        best_col = random.choice(valid_locations)
        ordered_moves = sorted(valid_locations, key=lambda x: abs(x - COLS // 2))
        for col in ordered_moves:
            row = get_next_open_row(board, col)
            if row is None:
                continue
            b_copy = deepcopy(board)
            drop_piece(b_copy, row, col, PLAYER_PIECE)
            new_score = minimax(b_copy, depth - 1, alpha, beta, True)[1]
            if new_score < value:
                value = new_score
                best_col = col
            beta = min(beta, value)
            if alpha >= beta:
                break
        return best_col, value


def pick_best_move(board, piece):
    valid_locations = get_valid_locations(board)
    best_score = -math.inf
    best_col = random.choice(valid_locations)
    for col in valid_locations:
        row = get_next_open_row(board, col)
        temp_board = deepcopy(board)
        drop_piece(temp_board, row, col, piece)
        score = score_position(temp_board, piece)
        if score > best_score:
            best_score = score
            best_col = col
    return best_col


def full_board(board):
    return all(board[0][c] != EMPTY for c in range(COLS))


def play_game(ai_depth=4):
    board = create_board()
    game_over = False

    # choose sides
    while True:
        choice = input("Do you want to go first? (y/n) ").strip().lower()
        if choice in ('y', 'n'):
            player_turn = True if choice == 'y' else False
            break
        else:
            print("Please enter 'y' or 'n'")

    print_board(board)

    while not game_over:
        if player_turn:
            # Human move
            valid = False
            while not valid:
                try:
                    col = int(input(f"Your turn (0-{COLS-1}): "))
                except ValueError:
                    print("Invalid input. Enter a column number.")
                    continue
                if 0 <= col < COLS and is_valid_location(board, col):
                    row = get_next_open_row(board, col)
                    drop_piece(board, row, col, PLAYER_PIECE)
                    valid = True
                else:
                    print("Column full or out of range. Try again.")

            print_board(board)

            if winning_move(board, PLAYER_PIECE):
                print("You win! 🎉")
                game_over = True
            elif full_board(board):
                print("Game is a draw.")
                game_over = True

            player_turn = False

        else:
            # AI move
            print("AI is thinking...")
            col, minimax_score = minimax(board, ai_depth, -math.inf, math.inf, True)
            # If minimax returns None (shouldn't), pick best move heuristically
            if col is None:
                col = pick_best_move(board, AI_PIECE)
            row = get_next_open_row(board, col)
            drop_piece(board, row, col, AI_PIECE)
            print(f"AI places in column {col}")
            print_board(board)

            if winning_move(board, AI_PIECE):
                print("AI wins. Better luck next time! 🤖")
                game_over = True
            elif full_board(board):
                print("Game is a draw.")
                game_over = True

            player_turn = True

    print("Game over.")


def main():
    print("Connect Four - 4 in a Row (Terminal)")
    while True:
        try:
            depth = int(input("Choose AI search depth (recommended 3-6): "))
            if depth >= 1:
                break
            else:
                print("Please provide a positive integer.")
        except ValueError:
            print("Please enter a valid integer.")

    play_game(ai_depth=depth)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nInterrupted. Goodbye!')
        sys.exit(0)
