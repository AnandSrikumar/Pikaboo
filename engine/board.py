from collections import deque

from engine.card import Card, State
import random

class AlreadySelectedException(Exception):
    ...

class Board:
    def __init__(self, symbols: list[str], rows=3, cols=4):        
        self.num_cards = rows * cols
        self.num_selected = 0
        self.matches = 0
        self.symbols = symbols
        self.board: list[list[Card]] = self._initialize_board(rows, cols)
        self.revealed = deque(maxlen=2)

    def _initialize_board(self, rows, cols):
        selected_symbols = random.sample(self.symbols, self.num_cards//2)
        symbol_indices = [(x, symbol) for x, symbol in enumerate(selected_symbols)]
        full_symbols = symbol_indices + symbol_indices
        random.shuffle(full_symbols)
        curr_sym_idx = 0
        board = []
        for x in range(rows):
            row = []
            for y in range(cols):
                s_idx, sym = full_symbols[curr_sym_idx] 
                card = Card(row=x, col=y, state=State.HIDDEN, symbol_id=s_idx, symbol_path=sym)
                row.append(card)
                curr_sym_idx += 1
            board.append(row)
        return board

    def select_card(self, row: int, col: int):
        if self.board[row][col].state != State.HIDDEN:
            raise AlreadySelectedException("Card is already selected....")
        self.board[row][col].state = State.REVEALED
        self.num_selected += 1
        self.revealed.append((row, col))

    def poll_card_match(self):
        if self.num_selected & 1:
            return
        r1, c1 = self.revealed[0]
        r2, c2 = self.revealed[1]
        pick1 = self.board[r1][c1]
        pick2 = self.board[r2][c2]        
        if pick1.symbol_id == pick2.symbol_id:
            self.board[r1][c1].state = State.MATCHED
            self.board[r2][c2].state = State.MATCHED
            self.matches += 2
        else:
            self.board[r1][c1].state = State.HIDDEN
            self.board[r2][c2].state = State.HIDDEN

    def is_game_finished(self):
        return self.matches == self.num_cards
        