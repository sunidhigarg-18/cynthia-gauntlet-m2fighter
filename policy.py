CHART = {
    "normal":   {"rock": 0.5, "steel": 0.5, "ghost": 0},
    "fire":     {"fire": 0.5, "water": 0.5, "grass": 2, "ice": 2, "bug": 2,
                 "rock": 0.5, "dragon": 0.5, "steel": 2},
    "water":    {"fire": 2, "water": 0.5, "grass": 0.5, "ground": 2,
                 "rock": 2, "dragon": 0.5},
    "electric": {"water": 2, "electric": 0.5, "grass": 0.5, "ground": 0,
                 "flying": 2, "dragon": 0.5},
    "grass":    {"fire": 0.5, "water": 2, "grass": 0.5, "poison": 0.5,
                 "ground": 2, "flying": 0.5, "bug": 0.5, "rock": 2,
                 "dragon": 0.5, "steel": 0.5},
    "ice":      {"fire": 0.5, "water": 0.5, "grass": 2, "ice": 0.5,
                 "ground": 2, "flying": 2, "dragon": 2, "steel": 0.5},
    "fighting": {"normal": 2, "ice": 2, "poison": 0.5, "flying": 0.5,
                 "psychic": 0.5, "bug": 0.5, "rock": 2, "ghost": 0,
                 "dark": 2, "steel": 2},
    "poison":   {"grass": 2, "poison": 0.5, "ground": 0.5, "rock": 0.5,
                 "ghost": 0.5, "steel": 0},
    "ground":   {"fire": 2, "electric": 2, "grass": 0.5, "poison": 2,
                 "flying": 0, "bug": 0.5, "rock": 2, "steel": 2},
    "flying":   {"electric": 0.5, "grass": 2, "fighting": 2, "bug": 2,
                 "rock": 0.5, "steel": 0.5},
    "psychic":  {"fighting": 2, "poison": 2, "psychic": 0.5, "dark": 0,
                 "steel": 0.5},
    "bug":      {"fire": 0.5, "grass": 2, "fighting": 0.5, "poison": 0.5,
                 "flying": 0.5, "psychic": 2, "ghost": 0.5, "dark": 2,
                 "steel": 0.5},
    "rock":     {"fire": 2, "ice": 2, "fighting": 0.5, "ground": 0.5,
                 "flying": 2, "bug": 2, "steel": 0.5},
    "ghost":    {"normal": 0, "psychic": 2, "ghost": 2, "dark": 0.5,
                 "steel": 0.5},
    "dragon":   {"dragon": 2, "steel": 0.5},
    "dark":     {"fighting": 0.5, "psychic": 2, "ghost": 2, "dark": 0.5,
                 "steel": 0.5},
    "steel":    {"fire": 0.5, "water": 0.5, "electric": 0.5, "ice": 2,
                 "rock": 2, "steel": 0.5},
}


def effectiveness(move_type, defender_types):
    mult = 1.0
    for d in defender_types:
        mult *= CHART.get(move_type, {}).get(d, 1.0)
    return mult


def move_score(move, own_types, opp_types):
    power = move.get("power") or 0
    acc = (move.get("accuracy") or 100) / 100.0
    stab = 1.5 if move.get("type") in own_types else 1.0
    return power * acc * stab * effectiveness(move.get("type", "normal"), opp_types)


def threat(opp_types, my_types):
    worst = 0.0
    for t in opp_types:
        worst = max(worst, effectiveness(t, my_types))
    return max(worst, 0.25)


def choose_move(state):
    legal = state.get("legal_actions", [])
    if not legal:
        return {"action": "struggle"}

    move_actions = [a for a in legal if a.get("action") == "move"]
    switch_actions = [a for a in legal if a.get("action") == "switch"]

    if any(a.get("action") == "struggle" for a in legal) and not move_actions:
        return {"action": "struggle"}

    opp_types = state.get("opponent_active", {}).get("types", [])

    if not move_actions:
        if not switch_actions:
            return {"action": "struggle"}
        best, best_score = switch_actions[0], -1.0
        party = state.get("party", [])
        for a in switch_actions:
            try:
                p = party[a.get("index", 0)]
                my_types = p.get("types", [])
                s = max(move_score(m, my_types, opp_types)
                        for m in p.get("moves", []))
                s = s / threat(opp_types, my_types)
            except Exception:
                continue
            if s > best_score:
                best_score, best = s, a
        return best

    own = state.get("active_pokemon", {})
    own_types = own.get("types", [])
    moves = own.get("moves", [])

    best, best_score = move_actions[0], -1.0
    for a in move_actions:
        i = a.get("index", 0)
        if i >= len(moves):
            continue
        s = move_score(moves[i], own_types, opp_types)
        if s > best_score:
            best_score, best = s, a
    return best
