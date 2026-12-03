from engine.board import Board

class Game:
    def __init__(self, config: dict):
        self._board = Board(config['assets']['symbols'], 
                           config['grid']['rows'],
                           config['grid']['cols'])

    def is_finished(self):
        return self._board.is_game_finished()

    @property
    def board(self):
        return self._board


    

    