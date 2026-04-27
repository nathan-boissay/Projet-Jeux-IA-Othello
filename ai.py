from model import BLACK, WHITE, EMPTY

# Positional weights for the evaluation function
# Corners are very valuable, edges are good, squares next to corners are bad
EVAL_WEIGHTS = [
    [ 100, -20,  10,   5,   5,  10, -20,  100],
    [ -20, -50,  -2,  -2,  -2,  -2, -50,  -20],
    [  10,  -2,   1,   1,   1,   1,  -2,   10],
    [   5,  -2,   1,   1,   1,   1,  -2,    5],
    [   5,  -2,   1,   1,   1,   1,  -2,    5],
    [  10,  -2,   1,   1,   1,   1,  -2,   10],
    [ -20, -50,  -2,  -2,  -2,  -2, -50,  -20],
    [ 100, -20,  10,   5,   5,  10, -20,  100]
]

def evaluate_board(board, player):
    """
    Evaluation function for the MinMax/AlphaBeta algorithms.
    Combines piece difference, positional weights, and mobility.
    """
    opponent = -player
    score = 0
    
    # 1. Positional advantage
    for r in range(8):
        for c in range(8):
            if board.grid[r][c] == player:
                score += EVAL_WEIGHTS[r][c]
            elif board.grid[r][c] == opponent:
                score -= EVAL_WEIGHTS[r][c]
                
    # 2. Mobility (number of valid moves)
    my_moves = len(board.get_valid_moves(player))
    opp_moves = len(board.get_valid_moves(opponent))
    score += (my_moves - opp_moves) * 10
    
    return score

def get_best_move(board, depth, ai_player, use_alphabeta=True):
    """
    Returns the best move (r, c) for the ai_player using the chosen algorithm.
    """
    valid_moves = board.get_valid_moves(ai_player)
    if not valid_moves:
        return None
        
    best_move = None
    best_value = float('-inf')
    
    for r, c in valid_moves:
        simulated_board = board.clone()
        simulated_board.apply_move(r, c, ai_player)
        
        if use_alphabeta:
            board_value = alphabeta(simulated_board, depth - 1, float('-inf'), float('inf'), False, ai_player)
        else:
            board_value = minmax(simulated_board, depth - 1, False, ai_player)
            
        if board_value > best_value:
            best_value = board_value
            best_move = (r, c)
            
    # If all moves yield the same negative value (inevitable loss), just pick the first one to avoid None
    if best_move is None and valid_moves:
        best_move = valid_moves[0]
            
    return best_move

def minmax(board, depth, maximizing_player, ai_player):
    """
    Basic MinMax algorithm without optimization.
    """
    if depth == 0 or board.is_game_over():
        return evaluate_board(board, ai_player)
        
    current_sim_player = ai_player if maximizing_player else -ai_player
    valid_moves = board.get_valid_moves(current_sim_player)
    
    # If no valid moves, turn passes to the other player
    if not valid_moves:
        simulated_board = board.clone()
        simulated_board.current_player = -current_sim_player
        return minmax(simulated_board, depth - 1, not maximizing_player, ai_player)

    if maximizing_player:
        max_eval = float('-inf')
        for r, c in valid_moves:
            simulated_board = board.clone()
            simulated_board.apply_move(r, c, current_sim_player)
            eval = minmax(simulated_board, depth - 1, False, ai_player)
            max_eval = max(max_eval, eval)
        return max_eval
    else:
        min_eval = float('inf')
        for r, c in valid_moves:
            simulated_board = board.clone()
            simulated_board.apply_move(r, c, current_sim_player)
            eval = minmax(simulated_board, depth - 1, True, ai_player)
            min_eval = min(min_eval, eval)
        return min_eval

def alphabeta(board, depth, alpha, beta, maximizing_player, ai_player):
    """
    AlphaBeta pruning algorithm (Part II requirement).
    """
    if depth == 0 or board.is_game_over():
        return evaluate_board(board, ai_player)
        
    current_sim_player = ai_player if maximizing_player else -ai_player
    valid_moves = board.get_valid_moves(current_sim_player)
    
    if not valid_moves:
        simulated_board = board.clone()
        simulated_board.current_player = -current_sim_player
        return alphabeta(simulated_board, depth - 1, alpha, beta, not maximizing_player, ai_player)

    if maximizing_player:
        max_eval = float('-inf')
        for r, c in valid_moves:
            simulated_board = board.clone()
            simulated_board.apply_move(r, c, current_sim_player)
            eval = alphabeta(simulated_board, depth - 1, alpha, beta, False, ai_player)
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break # Beta cut-off
        return max_eval
    else:
        min_eval = float('inf')
        for r, c in valid_moves:
            simulated_board = board.clone()
            simulated_board.apply_move(r, c, current_sim_player)
            eval = alphabeta(simulated_board, depth - 1, alpha, beta, True, ai_player)
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break # Alpha cut-off
        return min_eval
