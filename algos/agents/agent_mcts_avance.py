import random
import math
import time

POIDS = [
    [100, -20,  10,   5,   5,  10, -20, 100],
    [-20, -50,  -2,  -2,  -2,  -2, -50, -20],
    [ 10,  -2,   5,   1,   1,   5,  -2,  10],
    [  5,  -2,   1,   0,   0,   1,  -2,   5],
    [  5,  -2,   1,   0,   0,   1,  -2,   5],
    [ 10,  -2,   5,   1,   1,   5,  -2,  10],
    [-20, -50,  -2,  -2,  -2,  -2, -50, -20],
    [100, -20,  10,   5,   5,  10, -20, 100]
]

def evaluate_board(game, player):
    """
    Heuristique statique légère pour évaluer une position non terminale.
    Retourne une valeur normalisée dans [-1, 1]
    """
    p1_bb, p2_bb = game.board_to_int()
    total_pieces = p1_bb.bit_count() + p2_bb.bit_count()

    corners = [(0,0), (0,7), (7,0), (7,7)]
    my_corners = 0
    opp_corners = 0
    for (x, y) in corners:
        mask = 1 << (x * 8 + y)
        if player == 1:
            if p1_bb & mask:
                my_corners += 1
            if p2_bb & mask:
                opp_corners += 1
        else:
            if p2_bb & mask:
                my_corners += 1
            if p1_bb & mask:
                opp_corners += 1
    corner_score = (my_corners - opp_corners) / 4.0

    my_moves = len(game.valid_moves(player))
    opp_moves = len(game.valid_moves(-player))
    mobility_score = 0
    if my_moves + opp_moves > 0:
        mobility_score = (my_moves - opp_moves) / (my_moves + opp_moves)

    coin_score = (p1_bb.bit_count() - p2_bb.bit_count()) if player == 1 else (p2_bb.bit_count() - p1_bb.bit_count())
    coin_score = coin_score / 64.0

    empty_squares = 64 - total_pieces
    parity_score = 0.1 if empty_squares % 2 == 0 else -0.1

    # Pondérations simples
    return 0.4 * corner_score + 0.4 * mobility_score + 0.2 * coin_score + parity_score


def rollout(game, turn=1, max_depth=40, root_player=1):
    """
    Rollout limité : quelques coups aléatoires puis heuristique statique
    """
    nb = 0
    curr_player = turn
    moves = game.valid_moves(curr_player)
    if len(moves) == 0:
        curr_player = -curr_player
        moves = game.valid_moves(curr_player)

    while nb < max_depth and len(moves) != 0 and not game.game_over():
        x, y = random.choice(moves)
        game.make_move(x, y, curr_player)
        curr_player = -curr_player
        moves = game.valid_moves(curr_player)
        nb += 1
        if len(moves) == 0 and not game.game_over():
            curr_player = -curr_player
            moves = game.valid_moves(curr_player)

    if game.game_over():
        return game

    # Position non terminale : appliquer l'évaluation statique
    pseudo_score = evaluate_board(game, root_player) * 64.0
    class DummyGame:
        def __init__(self, score):
            self._score = score
        def score(self):
            return self._score
        def board_to_int(self):
            return game.board_to_int()
    return DummyGame(pseudo_score)

def heuristic_value(move):
    x, y = move
    weight = POIDS[x][y]
    return (weight + 50) / 150.0

def compute_dynamic_heuristic(game, player, move):
    game_copy = game.copy()
    game_copy.make_move(move[0], move[1], player)
    
    (p1_bb, p2_bb) = game_copy.board_to_int()
    total_pieces = p1_bb.bit_count() + p2_bb.bit_count()
    
    if total_pieces < 20:  
        w_coins = 0.1
        w_mobility = 0.5
        w_stability = 0.2
        w_parity = 0.2
    elif total_pieces < 50:  
        w_coins = 0.3
        w_mobility = 0.3
        w_stability = 0.2
        w_parity = 0.2
    else: 
        w_coins = 0.5
        w_mobility = 0.1
        w_stability = 0.3
        w_parity = 0.1
    
    corners = [(0,0), (0,7), (7,0), (7,7)]
    my_corners = 0
    opp_corners = 0
    (p1_board, p2_board) = game_copy.board_to_int()
    
    for (x, y) in corners:
        mask = 1 << (x * 8 + y)
        if player == 1:
            if p1_board & mask:
                my_corners += 1
            if p2_board & mask:
                opp_corners += 1
        else:
            if p2_board & mask:
                my_corners += 1
            if p1_board & mask:
                opp_corners += 1
    
    corner_score = (my_corners - opp_corners + 4) / 8.0
    
    my_moves = len(game_copy.valid_moves(player))
    opp_moves = len(game_copy.valid_moves(-player))
    
    if my_moves + opp_moves > 0:
        mobility_score = my_moves / (my_moves + opp_moves)
    else:
        mobility_score = 0.5
    
    edge_positions = []
    for i in range(8):
        edge_positions.extend([(0, i), (7, i), (i, 0), (i, 7)])
    edge_positions = list(set(edge_positions))
    
    my_stable = 0
    opp_stable = 0
    for (x, y) in edge_positions:
        mask = 1 << (x * 8 + y)
        if player == 1:
            if p1_board & mask:
                my_stable += 1
            if p2_board & mask:
                opp_stable += 1
        else:
            if p2_board & mask:
                my_stable += 1
            if p1_board & mask:
                opp_stable += 1
    
    if my_stable + opp_stable > 0:
        stability_score = my_stable / (my_stable + opp_stable)
    else:
        stability_score = 0.5
    
    empty_squares = 64 - total_pieces
    parity_score = 0.6 if empty_squares % 2 == 1 else 0.4
    
    final_score = (w_coins * corner_score + 
                   w_mobility * mobility_score + 
                   w_stability * stability_score + 
                   w_parity * parity_score)
    
    if move in corners:
        final_score = min(1.0, final_score + 0.3)
    
    x_squares = [(1,1), (1,6), (6,1), (6,6)]
    if move in x_squares and my_corners == 0:
        final_score = max(0.0, final_score - 0.2)
    
    return final_score

class MCTSNode:
    def __init__(self, game, player, parent, move=None):
        self.player = player              
        self.parent = parent
        self.move = move
        self.children = {}                   
        self.config = game.board_to_int()
        self.visits = 0
        self.wins = 0
        self.untried_moves = game.valid_moves(player)
        self.game = game
    
    def is_fully_expanded(self):
        return len(self.untried_moves) == 0

    def uct_value(self, total_visits, K=2.0, alpha=0.2, beta=3):
        if self.visits == 0:
            return float('inf')
        
        if self.move is not None and self.parent is not None:
            try:
                parent_game = self.parent.game
                h = compute_dynamic_heuristic(parent_game, -self.player, self.move)
            except:
                h = heuristic_value(self.move)
        else:
            h = 0.5
        
        if beta > 0:
            exploitation = (self.wins + beta * h) / (self.visits + beta)
        else:
            exploitation = self.wins / self.visits
        
        exploration = math.sqrt(K * math.log(total_visits) / self.visits)
        boost_heuristique = alpha * h
        
        return exploitation + exploration + boost_heuristique

    def best_move(self, K=2.0, alpha=0.2, beta=3):
        if not self.children:
            return (None, None)

        valeurs = {}                              
        for mv, child in self.children.items():    
            score = child.uct_value(self.visits, K, alpha, beta)   
            valeurs[mv] = score 

        meilleur_coup = max(valeurs, key=valeurs.get)
        return (meilleur_coup, self.children[meilleur_coup])

def K_adaptatif(nb_pieces):
    if nb_pieces < 20:
        return 2.0
    elif nb_pieces < 50:
        return 1.4
    else:
        return 0.8

class Agent:
    def __init__(self, board, nb_simu=1200, alpha=0.15, beta=2):
        self.board = board
        self.nb_simu = nb_simu
        self.alpha = alpha
        self.beta = beta
        self.nodes = {}

    def play(self, player):
        root_player = player
        config = self.board.board_to_int()
        cle = (config[0], config[1], player)
        
        if cle not in self.nodes:
            self.nodes[cle] = MCTSNode(self.board, player, None, move=None)
        
        racine = self.nodes[cle]
        
        p1_bb, p2_bb = self.board.board_to_int()
        nb_pieces = p1_bb.bit_count() + p2_bb.bit_count()
        K_dynamique = K_adaptatif(nb_pieces)
        
        start_time = time.perf_counter()
        max_time = 2.8  # garde-fou sous 3s
        sims = 0
        while sims < self.nb_simu and (time.perf_counter() - start_time) < max_time:
            game_copy = self.board.copy()
            noeud = racine
            joueur_courant = player
            chemin = [noeud]
            
            while noeud.is_fully_expanded() and not game_copy.game_over():
                coup, noeud_enfant = noeud.best_move(K_dynamique, self.alpha, self.beta)
                if coup is None:
                    break
                game_copy.make_move(coup[0], coup[1], joueur_courant)
                joueur_courant = -joueur_courant
                noeud = noeud_enfant
                chemin.append(noeud)
            
            if not game_copy.game_over() and not noeud.is_fully_expanded():
                coup = random.choice(noeud.untried_moves)
                noeud.untried_moves.remove(coup)
                game_copy.make_move(coup[0], coup[1], joueur_courant)
                joueur_courant = -joueur_courant
                nouveau_noeud = MCTSNode(game_copy, joueur_courant, noeud, move=coup)
                noeud.children[coup] = nouveau_noeud
                config_new = game_copy.board_to_int()
                cle_new = (config_new[0], config_new[1], joueur_courant)
                self.nodes[cle_new] = nouveau_noeud
                noeud = nouveau_noeud
                chemin.append(noeud)
            
            p1_bb, p2_bb = game_copy.board_to_int()
            empty_squares = 64 - (p1_bb.bit_count() + p2_bb.bit_count())
            if empty_squares <= 12:
                # Finir la partie pour obtenir un score exact
                while not game_copy.game_over():
                    mv_list = game_copy.valid_moves(joueur_courant)
                    if not mv_list:
                        joueur_courant = -joueur_courant
                        continue
                    mv = random.choice(mv_list)
                    game_copy.make_move(mv[0], mv[1], joueur_courant)
                    joueur_courant = -joueur_courant
                score = game_copy.score()
            else:
                game_final = rollout(game_copy, joueur_courant, max_depth=40, root_player=root_player)
                score = game_final.score()
            if score > 0:
                resultat = 1
            elif score < 0:
                resultat = -1
            else:
                resultat = 0
            
            for noeud_chemin in chemin:
                noeud_chemin.visits += 1
                
                # Comptabilise les victoires du point de vue du joueur racine
                if resultat == root_player:
                    noeud_chemin.wins += 1
                elif resultat == 0:
                    noeud_chemin.wins += 0.5
            sims += 1
        
        if not racine.children:
            coups = self.board.valid_moves(player)
            if coups:
                return coups[0]
            return (-1, -1)
        
        meilleur_coup = None
        max_visites = -1
        
        for coup, enfant in racine.children.items():
            if enfant.visits > max_visites:
                max_visites = enfant.visits
                meilleur_coup = coup
        
        return meilleur_coup

    def reward(self):
        pass

    def reset(self):
        pass

