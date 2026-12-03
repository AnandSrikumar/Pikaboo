from pathlib import Path

from engine.game import Game
from engine.utils import read_config

config = read_config(Path(__file__).resolve().with_name("configs.json"))
game = Game(config)

def print_b(board):
    for row in board:
        for col in row:
            print(f"{col.symbol_id}{col.state}", end=' ')
        print()

while True:
    inp = input("enter row, col ex: 0,0\n\n")
    r, c = inp.split(",")
    r = int(r)
    c = int(c)
    game.board.select_card(r, c)
    game.board.poll_card_match()    
    print_b(game.board.board)
    if game.is_finished():
        print("done")
        break
    
