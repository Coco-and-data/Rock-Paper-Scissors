def player(prev_play, opponent_history=[]):
    """
    Función que juega Rock, Paper, Scissors usando detección de patrones
    """
    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}
    if not prev_play:
        opponent_history.clear()
        return 'P'
    opponent_history.append(prev_play)
    if len(opponent_history) < 5:
        return ideal_response[prev_play]
    last_four = "".join(opponent_history[-4:])
    pattern_dict = {}
    for i in range(len(opponent_history) - 4):
        pattern = "".join(opponent_history[i:i+4])
        if i + 4 < len(opponent_history):
            next_move = opponent_history[i + 4]
            
            if pattern in pattern_dict:
                pattern_dict[pattern].append(next_move)
            else:
                pattern_dict[pattern] = [next_move]
    if last_four in pattern_dict:
        possible_moves = pattern_dict[last_four]
        prediction = max(set(possible_moves), key=possible_moves.count)
        return ideal_response[prediction]
    last_three = "".join(opponent_history[-3:])
    pattern_dict_3 = {}
    
    for i in range(len(opponent_history) - 3):
        pattern = "".join(opponent_history[i:i+3])
        if i + 3 < len(opponent_history):
            next_move = opponent_history[i + 3]
            
            if pattern in pattern_dict_3:
                pattern_dict_3[pattern].append(next_move)
            else:
                pattern_dict_3[pattern] = [next_move]
    
    if last_three in pattern_dict_3:
        possible_moves = pattern_dict_3[last_three]
        prediction = max(set(possible_moves), key=possible_moves.count)
        return ideal_response[prediction]
    recent_history = opponent_history[-10:] if len(opponent_history) > 10 else opponent_history
    
    most_common = max(set(recent_history), key=recent_history.count)
    return ideal_response[most_common]
