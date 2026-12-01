import csv, numpy as np, matplotlib.pyplot as plt
from dice import Dice
from scorecard import Scorecard, calculate_score
from simulator import best_hold

dice = Dice()
card = Scorecard()
round_5_score = 0
num_sims = 300

for round_num in range(1, 14):
    open_categories = card.get_open_categories()
    dice.roll()
    for i in range(2):
        seq_result = best_hold(dice.values, open_categories, num_sims, multiprocessing=False)
        if len(keep_indices) == 5:
            break
        else:
            dice.roll(keep_indices)
    best_play = max(open_categories, key=lambda category: calculate_score(category, dice.values))
    card.record_score(best_play, dice.values)
    if round_num == 5:
        round_5_score = card.total_score()

with open(filename, mode='w', newLine=" ") as f:
    writer = csv.writer(f)
    writer.writerow(["round_5_score", "Final_Score"])
    for i in rance(num_sims):
        r5, final = simulate_bot_game(num_sims=300)
        writer.writerow([r5, final])