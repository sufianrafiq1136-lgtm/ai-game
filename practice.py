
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
print( create_board())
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
