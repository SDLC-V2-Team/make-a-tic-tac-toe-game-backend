import pytest
from tic_tac_toe import TicTacToe

def test_initial_board_empty():
    game = TicTacToe()
    assert game.board == [' '] * 9
    assert game.current_player == 'X'
    assert game.winner is None

def test_make_move_valid():
    game = TicTacToe()
    result = game.make_move(0)
    assert result is True
    assert game.board[0] == 'X'

def test_make_move_invalid():
    game = TicTacToe()
    # Negative
    assert game.make_move(-1) is False
    # Out of range
    assert game.make_move(9) is False
    # Already taken
    game.make_move(0)
    assert game.make_move(0) is False

def test_check_win():
    game = TicTacToe()
    # No win yet
    assert game.check_win() is None
    # Row win for X
    game.board = ['X', 'X', 'X', ' ', ' ', ' ', ' ', ' ', ' ']
    assert game.check_win() == 'X'
    # Diagonal win for O
    game = TicTacToe()
    game.board = ['O', ' ', ' ', ' ', 'O', ' ', ' ', ' ', 'O']
    assert game.check_win() == 'O'
    # Column win
    game.board = [' ', 'X', ' ', ' ', 'X', ' ', ' ', 'X', ' ']
    assert game.check_win() == 'X'

def test_is_full_and_switch():
    game = TicTacToe()
    assert game.is_full() is False
    game.board = ['X'] * 9
    assert game.is_full() is True
    # Switch player
    game.current_player = 'X'
    game.switch_player()
    assert game.current_player == 'O'
    game.switch_player()
    assert game.current_player == 'X'