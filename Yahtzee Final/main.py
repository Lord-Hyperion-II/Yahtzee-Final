import argparse
import time
from play import play_game
from simulator import best_hold, evaluate_hold
from game_analytics import generate_dataset, run_linear_regression

#single CLI entry point for the entire project using argparse module
def main():
    #argument parser object to read command lines
    parser = argparse.ArgumentParser(
        description="Yahtzee Game Engine, Parallel Monte Carlo Simulator & Score Predictor"
    )

    #define the modes, restricts to just these 3 options and defaults to just 'play', push any button to start lol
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

    #start the game with the user playing
    if args.mode == 'play':
        play_game()

    #single core vs multi core benchmark test with pre inplimented values
    elif args.mode == 'benchmark':
        print("General Working Test")
        test_dice = [6, 6, 2, 3, 5]
        open_cats = ['sixes', 'three_of_a_kind', 'chance']
        print("Dice Being Tested, ", test_dice)
        print("Open catagories for the test, ", open_cats)
        print("Average score on next roll when...")
        print("Hold nothin: ", evaluate_hold(test_dice, [], open_cats))
        print("Hold two 6's: ", evaluate_hold(test_dice, [0, 1], open_cats))
        
        test2_dice = [4, 4, 2, 4, 6]
        open_cats2 = ['fours', 'three_of_a_kind', 'full_house', 'chance']
        start = time.perf_counter()
        seq_result = best_hold(test2_dice, open_cats2, num_sims=5000, multiprocessing=False)
        print("\nTesting new set of dice and open catagories for time ellipst to find the best average score and dice to hold")
        print("Dice Being Tested, ", test2_dice)
        print("Open catagories for the test, ", open_cats2)
        print(f"Sequential: {seq_result} in {time.perf_counter() - start:.2f}s")
        start = time.perf_counter()
        mp_result = best_hold(test2_dice, open_cats2, num_sims=5000, multiprocessing=True)
        print(f"Multiprocessing: {mp_result} in {time.perf_counter() - start:.2f}s")

    #Bot data generation and linear regression
    elif args.mode == 'analyze':
        generate_dataset(num_games=args.play)
        run_linear_regression()

#Multiprocessing catch guard
if __name__ == "__main__":
    main()