import csv, numpy as np, matplotlib.pyplot as plt
from dice import Dice
from scorecard import Scorecard, calculate_score
from simulator import best_hold

#plays a full 13 round game automaticly using the monte carlo sim to choose which dice to hold on each turn
def simulate_bot_game(num_sims = 100):

    #Setup new dice cup and empty scorecard for each sim
    dice = Dice()
    card = Scorecard()
    round_5_score = 0

    #Standard Yahtzee is 13 rounds, one round per scorecard spot
    for round_num in range(1, 14):
        open_categories = card.get_open_categories()
        dice.roll() #starts the first roll of all 5 dice

        #Up to 2 rerolles based on the Monte Carlo sim
        for roll in range(2):
            keep_indices, expected = best_hold(dice.values, open_categories, num_sims, multiprocessing=False)
            if len(keep_indices) == 5:
                break #no point rerolling 0 dice if all 5 are held
            else:
                dice.roll(keep_indices)

        #Picking open catagory that gives the most points on the final roll. simple and greedy, high values not smart plays
        best_play = max(open_categories, key=lambda category: calculate_score(category, dice.values))
        card.record_score(best_play, dice.values)

        #Record the mid game score at round 5 as data for predictive regression 
        if round_num == 5:
            round_5_score = card.total_score()

    return round_5_score, card.total_score()

#simulates bots games, saves round 5 scores and final score to dataset for the math later
def generate_dataset(num_games=100, filename="yahtzee_data.csv"):
    #Running multiple bot games and save round 5 and final scores to .cvs file
    #(mode w = write mode, new file/write over old file) (as f is shorhand for file saying this file is 'f') Yes I was lost
    with open(filename, mode='w', newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["round_5_score", "Final_Score"])
        for i in range(num_games):
            r5, final = simulate_bot_game(num_sims=300)
            writer.writerow([r5, final])

#reads the CSV data and calculates linear regression using NumPy to predict final score based on round 5 score
def run_linear_regression(filename="yahtzee_data.csv"):
    x_list, y_list = [], []

    #Read the saves .csv file data into lists for formule
    with open(filename, mode='r') as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            x_list.append(float(row[0]))
            y_list.append(float(row[1]))

    x = np.array(x_list)
    y = np.array(y_list)

    #Statistical fomulas for slope (m) and y-intercept (c)
    mean_x = np.mean(x)
    mean_y = np.mean(y)
    m = np.sum((x - mean_x) * (y - mean_y)) / np.sum((x - mean_x) ** 2)
    c = mean_y - (m * mean_x)

    #prediction based on best fit line for 'Y'
    predictions = m * x + c
    print(f"Regression Equation: Final_Score = {m:.2f} * (Round_5_Score) + {c:.2f}")

    #Plotting the scatter data and regression line
    plt.figure(figsize=(8, 5))
    plt.scatter(x, y, color='blue', alpha=0.7, label="Bot Games (Actual)")
    plt.plot(x, predictions, color='red', linewidth=2, label=f"y = {m:.2f}x + {c:.2f}")
    plt.title("Yahtzee Score Prediction: Round 5 vs Final Score")
    plt.xlabel("Score After Round 5")
    plt.ylabel("Final Game Score")
    plt.legend()
    plt.savefig("regression_plot.png", dpi=150)
    plt.show()

#running the program test / guard execution during import
if __name__ == '__main__':
    generate_dataset(num_games=100)
    run_linear_regression()