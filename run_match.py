"""
Minimal demo to play a few moves between two agents.
Default: bitboard engine + AgentRandom (Black) vs advanced MCTS agent (White).
"""

from reversi.engines.bitreversi import BitboardReversi
from reversi.agents.agent_random import AgentRandom
from reversi.agents.agent_mcts_avance import Agent as AgentMCTSAvance


def play_n_moves(n=20):
    game = BitboardReversi()
    agents = {
        1: AgentRandom(game.copy()),  # Black
        -1: AgentMCTSAvance(game.copy(), nb_simu=300),  # White
    }
    agent_names = {
        1: "AgentRandom (Black)",
        -1: "Advanced MCTS agent (White)",
    }
    player = 1
    game.reset()
    for _ in range(n):
        if game.game_over():
            break
        agent = agents[player]
        agent.board = game.copy()
        moves = game.valid_moves(player)
        if not moves:
            player = -player
            continue
        mv = agent.play(player)
        if mv is None or mv not in moves:
            player = -player
            continue
        game.make_move(mv[0], mv[1], player)
        player = -player
    return game.score(), game


if __name__ == "__main__":
    score, final_game = play_n_moves(40)
    if score > 0:
        winner = "Black"
        margin = score
    elif score < 0:
        winner = "White"
        margin = -score
    else:
        winner = "Draw"
        margin = 0
    print("Agents: Black = AgentRandom | White = Advanced MCTS agent")
    print(f"Final score (black - white): {score} | Winner: {winner} (margin {margin})")
