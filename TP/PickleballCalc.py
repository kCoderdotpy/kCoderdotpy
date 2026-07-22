import json
from datetime import datetime
import matplotlib.pyplot as plt

# -----------------------------
# LOAD EXISTING STATS (if file exists)
# -----------------------------
def load_stats():
    try:
        with open("pickleball_stats.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return None

data = load_stats()

# Default players template
default_players = {
    "Aryan": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "h2h": {}, "dupr": 3.50, "dupr_history": []},
    "Kabir": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "h2h": {}, "dupr": 3.50, "dupr_history": []},
    "Nipun": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "h2h": {}, "dupr": 3.50, "dupr_history": []},
    "Ankit": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "h2h": {}, "dupr": 3.50, "dupr_history": []},
    "JK": {"wins": 0, "losses": 0, "pf": 0, "pa": 0, "h2h": {}, "dupr": 3.50, "dupr_history": []}
}

if data is None:
    players = default_players
    match_history = []
else:
    players = data.get("players", {})
    match_history = data.get("match_history", [])

    # SAFETY FIX: if players is empty, rebuild them
    if not players:
        players = default_players

# -----------------------------
# SAVE STATS TO FILE
# -----------------------------
def save_stats():
    data = {
        "players": players,
        "match_history": match_history
    }
    with open("pickleball_stats.json", "w") as f:
        json.dump(data, f, indent=4)

# -----------------------------
# RESET SEASON
# -----------------------------
def reset_season():
    for p in players:
        players[p]["wins"] = 0
        players[p]["losses"] = 0
        players[p]["pf"] = 0
        players[p]["pa"] = 0
        players[p]["h2h"] = {}
        players[p]["dupr"] = 3.50
        players[p]["dupr_history"] = []
    match_history.clear()
    save_stats()
    print("\n=== SEASON RESET COMPLETE ===\n")

# -----------------------------
# DUPR UPDATE SYSTEM
# -----------------------------
def update_dupr(winner, loser, pf, pa):
    diff = pf - pa
    rating_diff = players[winner]["dupr"] - players[loser]["dupr"]

    expected = 1 / (1 + 10 ** (-rating_diff / 10))
    actual = 1

    change = 0.04 * (actual - expected) * abs(diff)

    players[winner]["dupr"] += change
    players[loser]["dupr"] -= change

    players[winner]["dupr_history"].append(players[winner]["dupr"])
    players[loser]["dupr_history"].append(players[loser]["dupr"])

# -----------------------------
# RECORD A MATCH
# -----------------------------
def record_match(winner, loser, score, match_date):

    pf, pa = map(int, score.split("-"))

    players[winner]["wins"] += 1
    players[winner]["pf"] += pf
    players[winner]["pa"] += pa

    players[loser]["losses"] += 1
    players[loser]["pf"] += pa
    players[loser]["pa"] += pf

    if loser not in players[winner]["h2h"]:
        players[winner]["h2h"][loser] = {"wins": 0, "losses": 0}
    if winner not in players[loser]["h2h"]:
        players[loser]["h2h"][winner] = {"wins": 0, "losses": 0}

    players[winner]["h2h"][loser]["wins"] += 1
    players[loser]["h2h"][winner]["losses"] += 1

    update_dupr(winner, loser, pf, pa)

    match_history.append({
        "winner": winner,
        "loser": loser,
        "score": score,
        "date": match_date

    })

    save_stats()

# -----------------------------
# CALCULATIONS
# -----------------------------
def win_rate(p):
    games = p["wins"] + p["losses"]
    return p["wins"] / games if games > 0 else 0

def point_diff(p):
    return p["pf"] - p["pa"]

# -----------------------------
# GRAPH FUNCTION
# -----------------------------
def show_graphs():
    for name, stats in players.items():
        if len(stats["dupr_history"]) > 1:
            plt.plot(stats["dupr_history"], label=name)

    plt.title("DUPR Rating Over Time")
    plt.xlabel("Matches Played")
    plt.ylabel("DUPR")
    plt.legend()
    plt.show()

# -----------------------------
# INPUT LOOP
# -----------------------------
print("Type a winner name, 'done' to finish, 'reset' to reset season, or 'graph' to view DUPR graph.\n")

while True:
    winner = input("Winner (or 'done' / 'reset' / 'graph'): ")

    if winner.lower() == "done":
        break
    if winner.lower() == "reset":
        reset_season()
        continue
    if winner.lower() == "graph":
        show_graphs()
        continue

    winner = winner.title()
    if winner.upper() == "JK":
        winner = "JK"

    loser = input("Loser: ")
    loser = loser.title()
    if loser.upper() == "JK":
        loser = "JK"

    score = input("Score (e.g., 11-5): ")
    date_input = input("Date (YYYY-MM-DD or Enter for today): ")
date_input = input("Date (YYYY-MM-DD or Enter for today): ")

if date_input.strip() == "":
    match_date = datetime.now().strftime("%Y-%m-%d")
else:
    match_date = date_input.strip()


    

    

# -----------------------------
# RANKING
# -----------------------------
ranked = sorted(
    players.items(),
    key=lambda x: (win_rate(x[1]), point_diff(x[1]), x[1]["dupr"]),
    reverse=True
)

# -----------------------------
# LEADERBOARD
# -----------------------------
print("\nPickleball Leaderboard:")
for name, stats in ranked:
    diff = point_diff(stats)
    wr = win_rate(stats)
    print(f"{name:<10} W:{stats['wins']}  L:{stats['losses']}  WR:{wr:.2f}  PF:{stats['pf']}  PA:{stats['pa']}  Diff:{diff}  DUPR:{stats['dupr']:.2f}")

# -----------------------------
# HEAD-TO-HEAD
# -----------------------------
print("\nHead-to-Head Records:")
for name, stats in players.items():
    print(f"\n{name}:")
    for opponent, record in stats["h2h"].items():
        print(f"  vs {opponent}: {record['wins']} - {record['losses']}")

# -----------------------------
# MATCH HISTORY
# -----------------------------
print("\nMatch History:")
for m in match_history:
    print(f"{m['date']}: {m['winner']} def. {m['loser']} {m['score']}")
