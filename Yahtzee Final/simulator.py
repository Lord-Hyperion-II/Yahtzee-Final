import random, time
from scorecard import calculate_score
from itertools import combinations
from multiprocessing import Pool

#Monte Carlo extimator. Sims rerolls and keeps and returns the average best score on open catagories
def evaluate_hold(current_dice, keep_indices, open_categories, num_sims=5000):
    #pulls the face value of held dice
    kept_dice = [current_dice[i] for i in keep_indices]
    dice_to_roll = 5 - len(kept_dice)
    total_score = 0

    for i in range(num_sims):
        rolled = [random.randint(1, 6) for i in range(dice_to_roll)]
        sim_die_roll = kept_dice + rolled

        best_score = max(calculate_score(category, sim_die_roll) for category in open_categories)
        total_score += best_score

    return total_score / num_sims

#uses inertools combinations to generate all posible subbsets of the dice
def get_hold_options():
    options = []
    for i in range(6):
        for combo in combinations(range(5), i):
            options.append(list(combo))
    return options

#worker processes for multiprocessing
def _sim_run(args):
    current_dice, keep_indices, open_categories, num_sims = args
    avg_score = evaluate_hold(current_dice, keep_indices, open_categories, num_sims)
    return (keep_indices, avg_score)

#evaluates all 32 combinations and returns the highest single value score
def best_hold(current_dice, open_categories, num_sims=5000, multiprocessing=True):
    tasks = [(current_dice, keep, open_categories, num_sims) for keep in get_hold_options()]

    #makes worker processes across all cpu cores
    if multiprocessing:
        with Pool() as pool:
            results = pool.map(_sim_run, tasks)
    else:
        results = [_sim_run(t) for t in tasks]

    return max(results, key=lambda item: item[1])


#testing code
if __name__ == "__main__":
    test_dice = [6, 6, 2, 3, 5]
    open_cats = ['sixes', 'three_of_a_kind', 'chance']
    print("Hold nothin: ", evaluate_hold(test_dice, [], open_cats))
    print("Hold two 6's: ", evaluate_hold(test_dice, [0, 1], open_cats))

    test2_dice = [4, 4, 2, 4, 6]
    open_cats2 = ['fours', 'three_of_a_kind', 'full_house', 'chance']
    start = time.perf_counter()
    seq_result = best_hold(test2_dice, open_cats2, num_sims=5000, multiprocessing=False)
    print(f"Sequential: {seq_result} in {time.perf_counter() - start:.2f}s")
    start = time.perf_counter()
    seq_result = best_hold(test2_dice, open_cats2, num_sims=5000, multiprocessing=True)
    print(f"Multiprocessing: {seq_result} in {time.perf_counter() - start:.2f}s")