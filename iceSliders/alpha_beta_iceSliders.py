import math

# #can be used for reference
# def alphabeta(current_game, alpha, beta, maximizing_player):
#     #if we got to a terminal state, we need to return the score and no move, since were done
#     if current_game.is_terminal():
#         return current_game.get_score(), None

#     #if MAX is playing, we want to maximize the score, so we will look for the maximum score of all possible moves
#     if maximizing_player:
#         v = -math.inf
#         moves = current_game.get_moves()
#         for move in moves:
#             mx, next_move = alphabeta(move, alpha, beta, False)
#             #if the score of the move is greater than the current best score, we will update the best score and the best move
#             if v < mx:
#                 v = mx
#                 best_move = move
#             #alpha should be the maximum of the current alpha and the best score we have found so far
#             alpha = max(alpha, v)
#             #if the current best score is greater than or equal to beta, we can stop searching, since the minimizing player will not choose this path
#             if beta <= alpha:
#                 return v, None
#         return v, best_move


#     #if MIN is playing, we want to minimize the score, so we will look for the minimum score of all possible moves
#     else:
#         v = math.inf
#         moves = current_game.get_moves()
#         for move in moves:
#             mx, next_move = alphabeta(move, alpha, beta, True)
#             #if the score of the move is less than the current best score, we will update the best score and the best move
#             if v > mx:
#                 v = mx
#                 best_move = move
#             #beta should be the minimum of the current beta and the best score we have found so far
#             beta = min(beta, v)
#             #if the current best score is less than or equal to alpha, we can stop searching, since the maximizing player will not choose this path
#             if beta <= alpha:
#                 return v, None 
#         return v, best_move
    
def alphabeta_max(current_game):
    #add code here for alpha-beta
    return maximin(current_game) 

def alphabeta_min(current_game):
    #add code here for alpha-beta
    return minimax(current_game)


def maximin(current_game, alpha=-math.inf, beta=math.inf):
    if current_game.is_terminal():
        return current_game.get_score(), None
    v = -math.inf
    moves = current_game.get_moves()
    for move in moves:
        mx, next_move = minimax(move, alpha, beta)
        if v < mx:
            v = mx
            best_move = move
        #add code here for alpha-beta algorithm
        #alpha should be the maximum of the current alpha and the best score we have found so far
        alpha = max(alpha, v)
        #if the current best score is greater than or equal to beta, we can stop searching, since the minimizing player will not choose this path
        if beta <= alpha:
            return v, None
    return v, best_move


def minimax(current_game, alpha=-math.inf, beta=math.inf):
    if current_game.is_terminal():
        return current_game.get_score(), None
    v = math.inf
    moves = current_game.get_moves()
    for move in moves:
        mx, next_move = maximin(move, alpha, beta)
        if v > mx:
            v = mx
            best_move = move
        #add code here for alpha-beta algorithm
        #beta should be the minimum of the current beta and the best score we have found so far
        beta = min(beta, v)
        #if the current best score is less than or equal to alpha, we can stop searching, since the maximizing player will not choose this path
        if beta <= alpha:
            return v, None
    return v, best_move
