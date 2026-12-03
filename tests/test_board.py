import pytest

from engine.card import Card, State
from engine.board import Board, AlreadySelectedException

def test_select_board():
    symbols = [
       "a", "b"
    ]
    b = Board(symbols, rows=2, cols=2)
    b.select_card(1, 1)
    assert b.board[1][1].state == State.REVEALED
    b.select_card(1,0)
    assert b.board[1][0].state == State.REVEALED
    with pytest.raises(AlreadySelectedException):
        b.select_card(1, 0)

def test_card_match():    
    symbols = [
        "x", "y"
    ]
    b = Board(symbols, rows=2, cols=2)
    b.board[0][0].symbol_id = 0
    b.board[0][1].symbol_id = 0
    b.select_card(0,0)
    b.select_card(0,1)
    b.poll_card_match()
    print(b.revealed,'...', b.num_selected)
    assert b.board[0][1].state == State.MATCHED
