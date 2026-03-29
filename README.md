# Reversi AI Lab

Laboratoire Reversi (Othello) pour tester et comparer différentes approches : moteurs bitboard/numpy, agent aléatoire, bandits multi-bras, MCTS basique et MCTS avancé avec heuristiques et budget temps.
Un script de démo rejoue des scénarios en quelques lignes.

## Structure

```
reversi/
├── engines/
│   ├── bitreversi.py        # Moteur bitboard
│   └── reversi.py           # Moteur numpy
├── agents/
│   ├── agent_random.py      # Agent aléatoire
│   ├── agent_bandits.py     # Bandits multi-bras (Random, Greedy, Epsilon-greedy, UCB)
│   ├── agent_mcts_simple.py # MCTS basique
│   └── agent_mcts_avance.py # MCTS avancé (heuristique dynamique, budget temps)
run_match.py                 # Exemple minimal pour faire jouer deux agents
```

## Prérequis

- Python 3.10+ (bibliothèque standard uniquement)

## Démo rapide

```bash
python run_match.py
```

Par défaut : Noir = `AgentRandom`, Blanc = `AgentMCTS avancé` (moteur bitboard), ~40 coups.
Affiche le score final (noir - blanc) et le gagnant.

## Utilisation

```python
from reversi.engines.bitreversi import BitboardReversi
from reversi.agents.agent_mcts_avance import Agent as MCTSAvance
from reversi.agents.agent_random import AgentRandom

game = BitboardReversi()
agent_black = MCTSAvance(game.copy(), nb_simu=300)
agent_white = AgentRandom(game.copy())

move = agent_black.play(1)
# agent.play(player) renvoie (row, col) ou (-1, -1) si aucun coup légal.
```
