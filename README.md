# Reversi AI Lab – Agents & Engines

Compact Reversi (Othello) lab to test and compare approaches: bitboard/numpy engines, random agent, multi-armed bandits, basic MCTS, and advanced MCTS with heuristics and time budget. A minimal demo script replays scenarios in a few lines.

## Structure
- `algos/engines/`
  - `bitreversi.py`: bitboard engine.
  - `reversi.py`: numpy engine.
- `algos/agents/`
  - `agent_random.py`: random agent.
  - `agent_bandits.py`: multi-armed bandits (Random, Greedy, Epsilon-greedy, UCB).
  - `agent_mcts_simple.py`: basic MCTS.
  - `agent_mcts_avance.py`: advanced MCTS (dynamic heuristic, time budget). **Most complex.**
- `demo_play.py`: minimal example to make two agents play a few moves.

## Requirements
- Python 3.10+ (standard library only).

## Quick demo
```bash
python demo_play.py
```
Default: Black = AgentRandom, White = AgentMCTS advanced (bitboard engine), ~40 plies. Prints final score (black - white) and winner.

## Quick usage
```python
from algos.engines.bitreversi import BitboardReversi
from algos.agents.agent_mcts_avance import Agent as MCTSAvance
from algos.agents.agent_random import AgentRandom

game = BitboardReversi()
agent_black = MCTSAvance(game.copy(), nb_simu=300)
agent_white = AgentRandom(game.copy())
move = agent_black.play(1)
```
`agent.play(player)` returns `(row, col)` or `(-1, -1)` if no legal move.

