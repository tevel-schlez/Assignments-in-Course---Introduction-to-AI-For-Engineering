
def base_heuristic(curr_state):
    #add code here
    original_player = curr_state.get_curr_player()
    curr_state.set_curr_player(1)
    p1_moves = curr_state.potential_moves()
    curr_state.set_curr_player(2)
    p2_moves = curr_state.potential_moves()
    curr_state.set_curr_player(original_player)
    return len(p1_moves) - len(p2_moves)


def advanced_heuristic(curr_state):
    return 0
