import argparse
import time
from play import play_game
from simulator import best_hold, evaluate_hold
from game_analytics import generate_dataset, run_linear_regression

def main():
    #argument parser object
    parser = argparse.ArgumentParser(
        description="Yahtzee Game Engine, Parallel Monte Carlo Simulator & Score Predictor"
    )

    #define the modes
    parser.add_argument(
        "--mode",
        choices=['play', 'benchmark', 'analyze'],
        default='play',
        help="Mode to run: 'play' (Game), 'benchmark' (multiprocessing), or 'analyze' (regression)",
    )

    #Defining the play flag to control how many bots run
    parser.add_argument(
        "--play",
        type=int,
        default=100,
        help="Number of bot games to simulate for linear regression (default 100)",
    )

    #Parse the flag from the terminal into args
    args = parser.parse_args()

    if args.mode == 'play':
        play_game()

    elif args.mode == 'benchmark':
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

    elif args.mode == 'analyze':
        generate_dataset(num_games=args.play)
        run_linear_regression()

#Multiprocessing catch 
if __name__ == "__main__":
    main()