#!/usr/bin/env python3
"""Command-line Tic Tac Toe game for two human players.

Usage:
    python tic_tac_toe.py
"""


class TicTacToe:
    """A simple Tic Tac Toe game engine."""

    def __init__(self):
        """Initialize an empty 3x3 board."""
        self.board = [' '] * 9
        self.current_player = 'X'
        self.winner = None

    def print_board(self):
        """Display the current board state."""
        print('\n' + '-' * 13)
        for i in range(3):
            row = ' | '.join(self.board[i*3:(i+1)*3])
            print(f' {row} ')
            print('-' * 13)
        print()

    def check_win(self):
        """Check if the current player has won.

        Returns:
            str or None: The winning player ('X' or 'O'), or None.
        """
        win_patterns = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],    # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],    # columns
            [0, 4, 8], [2, 4, 6]                 # diagonals
        ]
        for pattern in win_patterns:
            if (self.board[pattern[0]] == self.board[pattern[1]] ==
                    self.board[pattern[2]] and self.board[pattern[0]] != ' '):
                self.winner = self.board[pattern[0]]
                return self.winner
        return None

    def is_full(self):
        """Check if the board is full (no empty spaces).

        Returns:
            bool: True if board is full, False otherwise.
        """
        return ' ' not in self.board

    def make_move(self, position):
        """Place the current player's mark at the given position.

        Args:
            position (int): Board index (0-8).

        Returns:
            bool: True if move was valid and made, False otherwise.
        """
        if position < 0 or position > 8:
            return False
        if self.board[position] != ' ':
            return False
        self.board[position] = self.current_player
        return True

    def switch_player(self):
        """Switch to the other player."""
        self.current_player = 'O' if self.current_player == 'X' else 'X'

    def play(self):
        """Run the main game loop for two human players."""
        print("Welcome to Tic Tac Toe!")
        self.print_board()

        while True:
            try:
                move = input(f"Player {self.current_player}, enter position (1-9): ")
                position = int(move) - 1  # Convert 1-based to 0-based
            except (ValueError, EOFError):
                print("Invalid input. Please enter a number between 1 and 9.")
                continue

            if not self.make_move(position):
                print("Position already taken or invalid. Try again.")
                continue

            self.print_board()

            if self.check_win():
                print(f"Player {self.winner} wins!")
                break
            if self.is_full():
                print("It's a draw!")
                break

            self.switch_player()


if __name__ == '__main__':
    game = TicTacToe()
    game.play()
