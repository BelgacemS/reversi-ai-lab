"""
Démo minimale pour jouer quelques coups entre deux agents.
Par défaut : moteur bitboard + AgentRandom vs AgentMCTS avancé
"""

from algos.engines.bitreversi import BitboardReversi
from algos.agents.agent_random import AgentRandom
from algos.agents.agent_mcts_avance import Agent as AgentMCTSAvance


def play_n_moves(n=20):
    game = BitboardReversi()
    agents = {
        1: AgentRandom(game.copy()),  # Noir
        -1: AgentMCTSAvance(game.copy(), nb_simu=300),  # Blanc
    }
    agent_names = {
        1: "AgentRandom (Noir)",
        -1: "AgentMCTS avancé (Blanc)",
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
        winner = "Noir"
        margin = score
    elif score < 0:
        winner = "Blanc"
        margin = -score
    else:
        winner = "Égalité"
        margin = 0
    print("Agents : Noir = AgentRandom | Blanc = AgentMCTS avancé")
    print(f"Score final (noir - blanc) : {score}  |  Vainqueur : {winner} (écart {margin})")

