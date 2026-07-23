import json
import difflib
from datetime import datetime
import matplotlib.pyplot as plt

# -----------------------------
# NAME NORMALIZATION
# -----------------------------
def normalize(name):
    name = name.strip()
    if name.upper() == "JK":
        return "JK"
    return name.title()

# -----------------------------
# AUTO-COMPLETE + FUZZY MATCHING
# -----------------------------
def resolve_name(input_name, players):
    name = input_name.strip()

    # Normalize early
    if name.upper() == "JK":
        return "JK"

    # Exact match
    if name.title() in players:
        return name.title()

    # Prefix matches
    prefix_matches = [p for p in players if p.lower().startswith(name.lower())]

    if len(prefix_matches) == 1:
        return prefix_matches[0]

    if len(prefix_matches) > 1:
        print(f"Matches found: {', '.join(prefix_matches)}")
        choice = input(f"Pick one (1-{len(prefix_matches)}): ")
        try:
            idx = int(choice) - 1
            return prefix_matches[idx]
        except:
            print("Invalid choice.")
            return None

    # Fuzzy matching fallback
    fuzzy_matches = difflib.get_close_matches(name, players.keys(), n=3, cutoff=0.55)

    if len(fuzzy_matches) == 1:
        print(f"Auto-selected (fuzzy): {fuzzy_matches[0]}")
        return fuzzy_matches[0]

    if len(fuzzy_matches) > 1:
        print(f"Fuzzy matches: {', '.join(fuzzy_matches)}")
        choice = input(f"Pick one (1-{len(fuzzy_matches)}): ")
        try:
            idx = int(choice) - 1
            return fuzzy_matches[idx]
        except:
            print("Invalid choice.")
            return None

    print("No matching player found. Try again.")
    return None

# -----------------------------
# LOAD EXISTING STATS
# -----------------------------
def load_stats():
    try:
        with open("pickleball_stats_merged.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return None

data = load_stats()

default_players = {
    "Aryan": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "dupr": 3.50, "dupr_history": []},
    "Kabir": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "dupr": 3.50, "dupr_history": []},
    "Nipun": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "dupr": 3.50, "dupr_history": []},
    "Ankit": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "dupr": 3.50, "dupr_history": []},
    "JK": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "dupr": 3.50, "dupr_history": []},

    "Nimrod": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "dupr": 3.50, "dupr_history": []},
    "Sanvi": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "dupr": 3.50, "dupr_history": []},
    "TK": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "dupr": 3.60, "dupr_history": []},
    "Lokesh": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "dupr": 3.90, "dupr_history": []},
    "Shaurya Dad": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "dupr": 4.00, "dupr_history": []},
    "Arjun": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "dupr": 3.50, "dupr_history": []},
    "Aryen": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "dupr": 3.50, "dupr_history": []}
}

if data is None:
    players = default_players
    match_history = []
else:
    players = data.get("players", {})
    match_history = data.get("match_history", [])
    if not players:
        players = default_players

# -----------------------------
# SAVE
# -----------------------------
def save_stats():
    data = {"players": players, "match_history": match_history}
    with open("pickleball_stats_merged.json", "w") as f:
        json.dump(data, f, indent=4)

# -----------------------------
# TEAM RATING
# -----------------------------
def team_dupr(p1, p2):
    return (players[p1]["dupr"] + players[p2]["dupr"]) / 2

# -----------------------------
# EXPECTED OUTCOME (Singles)
# -----------------------------
def expected_outcome_singles(p1, p2):
    diff = players[p1]["dupr"] - players[p2]["dupr"]
    return 1 / (1 + 10 ** (-diff / 10))

# -----------------------------
# EXPECTED OUTCOME (Doubles)
# -----------------------------
def expected_outcome_doubles(teamA, teamB):
    diff = teamA - teamB
    return 1 / (1 + 10 ** (-diff / 10))

# -----------------------------
# SCORE PREDICTION
# -----------------------------
def predict_score(diff):
    margin = max(2, min(11, int(abs(diff) * 2)))
    if diff >= 0:
        return f"11-{11 - margin}"
    else:
        return f"{11 - margin}-11"

# -----------------------------
# DUPR UPDATE (Singles)
# -----------------------------
def update_dupr_singles(winner, loser, pf, pa, weight, winner_mult, loser_mult):
    diff = pf - pa
    rating_diff = players[winner]["dupr"] - players[loser]["dupr"]
    expected = 1 / (1 + 10 ** (-rating_diff / 10))
    actual = 1

    change = weight * (actual - expected) * abs(diff)
    change *= winner_mult

    players[winner]["dupr"] += change
    players[loser]["dupr"] -= change * loser_mult

    players[winner]["dupr_history"].append(players[winner]["dupr"])
    players[loser]["dupr_history"].append(players[loser]["dupr"])

# -----------------------------
# DUPR UPDATE (Doubles)
# -----------------------------
def update_dupr_doubles(w1, w2, l1, l2, pf, pa, weight, w_mult, l_mult):
    teamW = team_dupr(w1, w2)
    teamL = team_dupr(l1, l2)

    expected = expected_outcome_doubles(teamW, teamL)
    actual = 1
    diff = pf - pa

    change = weight * (actual - expected) * abs(diff)
    change *= w_mult

    players[w1]["dupr"] += change
    players[w2]["dupr"] += change
    players[l1]["dupr"] -= change * l_mult
    players[l2]["dupr"] -= change * l_mult

    for p in [w1, w2, l1, l2]:
        players[p]["dupr_history"].append(players[p]["dupr"])

# -----------------------------
# RECORD MATCH (Singles)
# -----------------------------
def record_match_singles(winner, loser, score, date, weight, winner_mult, loser_mult):
    pf, pa = map(int, score.split("-"))

    players[winner]["wins"] += 1
    players[winner]["pf"] += pf
    players[winner]["pa"] += pa

    players[loser]["losses"] += 1
    players[loser]["pf"] += pa
    players[loser]["pa"] += pf

    update_dupr_singles(winner, loser, pf, pa, weight, winner_mult, loser_mult)

    match_history.append({
        "type": "singles",
        "winner": winner,
        "loser": loser,
        "score": score,
        "date": date,
        "winner_condition": winner_mult,
        "loser_condition": loser_mult
    })

    save_stats()

# -----------------------------
# RECORD MATCH (Doubles)
# -----------------------------
def record_match_doubles(w1, w2, l1, l2, score, date, weight, w_mult, l_mult):
    pf, pa = map(int, score.split("-"))

    for p in [w1, w2]:
        players[p]["wins"] += 1
        players[p]["pf"] += pf
        players[p]["pa"] += pa

    for p in [l1, l2]:
        players[p]["losses"] += 1
        players[p]["pf"] += pa
        players[p]["pa"] += pf

    update_dupr_doubles(w1, w2, l1, l2, pf, pa, weight, w_mult, l_mult)

    match_history.append({
        "type": "doubles",
        "winners": [w1, w2],
        "losers": [l1, l2],
        "score": score,
        "date": date,
        "winner_condition": w_mult,
        "loser_condition": l_mult
    })

    save_stats()

# -----------------------------
# GRAPH
# -----------------------------
def show_graphs():
    for name, stats in players.items():
        history = stats.get("dupr_history", [])
        if len(history) > 0:
            plt.plot(history, marker="o", label=name)

    plt.title("DUPR Rating Over Time")
    plt.xlabel("Matches Played")
    plt.ylabel("DUPR")
    plt.legend()
    plt.show()

# -----------------------------
# INPUT LOOP
# -----------------------------
print("\nCommands: 'match', 'expect', 'seestats', 'graph', 'reset'\n")

while True:
    cmd = input("Command: ").strip().lower()

    if cmd == "reset":
        players = default_players
        match_history = []
        save_stats()
        print("Season reset.")
        continue

    if cmd == "graph":
        show_graphs()
        continue

    if cmd == "expect":
        mode = input("Singles or Doubles? ").strip().lower()

        if mode == "singles":
            p1 = resolve_name(input("Player 1: "), players)
            p2 = resolve_name(input("Player 2: "), players)
            if not p1 or not p2:
                continue

            exp = expected_outcome_singles(p1, p2)
            diff = players[p1]["dupr"] - players[p2]["dupr"]
            predicted_score = predict_score(diff)

            print(f"\nExpected win chance for {p1}: {exp:.2f}")
            print(f"Expected win chance for {p2}: {1-exp:.2f}")
            print(f"Predicted score: {predicted_score}\n")
            continue

        elif mode == "doubles":
            w1 = resolve_name(input("Team A Player 1: "), players)
            w2 = resolve_name(input("Team A Player 2: "), players)
            l1 = resolve_name(input("Team B Player 1: "), players)
            l2 = resolve_name(input("Team B Player 2: "), players)
            if not w1 or not w2 or not l1 or not l2:
                continue

            teamA = team_dupr(w1, w2)
            teamB = team_dupr(l1, l2)

            exp = expected_outcome_doubles(teamA, teamB)
            diff = teamA - teamB
            predicted_score = predict_score(diff)

            print(f"\nExpected win chance for Team {w1}/{w2}: {exp:.2f}")
            print(f"Expected win chance for Team {l1}/{l2}: {1-exp:.2f}")
            print(f"Predicted score: {predicted_score}\n")
            continue

        else:
            print("Invalid mode.")
            continue

    if cmd == "match":
        mode = input("Singles or Doubles? ").strip().lower()

        if mode == "singles":
            winner = resolve_name(input("Winner: "), players)
            loser = resolve_name(input("Loser: "), players)
            if not winner or not loser:
                continue

            score = input("Score (e.g., 11-5): ")

            date_input = input("Date (YYYY-MM-DD or Enter for today): ")
            match_date = date_input.strip() if date_input.strip() else datetime.now().strftime("%Y-%m-%d")

            match_type = input("Match type (casual / league / tournament): ").strip().lower()
            weight = 0.02 if match_type == "casual" else 0.04 if match_type == "league" else 0.06

            winner_condition = int(input("Condition of winner (1-10): "))
            loser_condition = int(input("Condition of loser (1-10): "))

            winner_mult = 1 + (winner_condition / 20)
            loser_mult = 1 + (loser_condition / 20)

            record_match_singles(winner, loser, score, match_date, weight, winner_mult, loser_mult)
            continue

        elif mode == "doubles":
            w1 = resolve_name(input("Winner 1: "), players)
            w2 = resolve_name(input("Winner 2: "), players)
            l1 = resolve_name(input("Loser 1: "), players)
            l2 = resolve_name(input("Loser 2: "), players)
            if not w1 or not w2 or not l1 or not l2:
                continue

            score = input("Score (e.g., 11-5): ")

            date_input = input("Date (YYYY-MM-DD or Enter for today): ")
            match_date = date_input.strip() if date_input.strip() else datetime.now().strftime("%Y-%m-%d")

            match_type = input("Match type (casual / league / tournament): ").strip().lower()
            weight = 0.02 if match_type == "casual" else 0.04 if match_type == "league" else 0.06

            winner_condition = int(input("Condition of winning team (1-10): "))
            loser_condition = int(input("Condition of losing team (1-10): "))

            winner_mult = 1 + (winner_condition / 20)
            loser_mult = 1 + (loser_condition / 20)

            record_match_doubles(w1, w2, l1, l2, score, match_date, weight, winner_mult, loser_mult)
            continue

        else:
            print("Invalid mode.")
            continue

    if cmd == "seestats":
        break

# -----------------------------
# LEADERBOARD
# -----------------------------
ranked = sorted(
    players.items(),
    key=lambda x: (x[1]["wins"], x[1]["pf"] - x[1]["pa"], x[1]["dupr"]),
    reverse=True
)

print("\nLeaderboard:")
for name, stats in ranked:
    diff = stats["pf"] - stats["pa"]
    print(f"{name:<12} W:{stats['wins']}  L:{stats['losses']}  PF:{stats['pf']}  PA:{stats['pa']}  Diff:{diff}  DUPR:{stats['dupr']:.2f}")

# -----------------------------
# MATCH HISTORY
# -----------------------------
print("\nMatch History:")
for m in match_history:
    if m["type"] == "singles":
        print(f"{m['date']}: {m['winner']} def. {m['loser']} {m['score']} (Cond W:{m['winner_condition']:.2f}, L:{m['loser_condition']:.2f})")
    else:
        w1, w2 = m["winners"]
        l1, l2 = m["losers"]
        print(f"{m['date']}: {w1}/{w2} def. {l1}/{l2} {m['score']} (Cond W:{m['winner_condition']:.2f}, L:{m['loser_condition']:.2f})")
