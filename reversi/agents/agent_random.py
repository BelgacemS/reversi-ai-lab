import random
from reversi.engines.bitreversi import BitboardReversi


class AgentRandom:

    def __init__(self, board: BitboardReversi):
        self.board = board

    def play(self, player):

        moves = self.board.valid_moves(player)
        if not moves:
            return (-1, -1)
        return random.choice(moves)

    def reward(self):
        pass

    def reset(self):
        pass
