from dice import Dice
from scorecard import Scorecard

#Runs a full 13 round game of Yahtzee from the dice and scorecard objects imported
def play_game():
    dice = Dice()
    card = Scorecard()

    #Game only lasts 13 rounds, one round for each scoreing position
    for round_num in range(1, 14):
        print(f"\n--- Round {round_num} of 13 ---")
        turn(dice, card)

    print("Game finished, final score\n", card.total_score())

#Handles the first roll and 2 re rolls
def turn(dice, card):
    #starts the turn with showing the open catagories and rolling a new cup of dice
    print(card.get_open_categories())
    print("Roll 1:")
    dice.roll()
    print(dice.values)

    #two rerolls per turn + escape options 
    for reroll in range(2):
        #validation loop so no turns are missed
        while True:
            print("What die values (based on positions 1-5) would you like to hold onto?" \
            "\nType ""All"" to reroll all or ""Finish"" to assign points. \nType ""exit"" to exit game")
            hold = input().strip()
            if hold.lower() == "exit":
                raise SystemExit("Exiting Game...")
            if hold.strip().lower() == "finish":
                break 
            elif hold.strip().lower() == "all":
                dice.roll()
                break
            else:
                parts = hold.split()
                #checks that valid numbers 1-5 are selected to hold
                if parts and all(x in ['1', '2', '3', '4', '5'] for x in parts):
                    #int(x) -1 so that the numbers match the index
                    keep_indices = [int(x) -1 for x in hold.split() if x in ["1", "2", "3", "4", "5"]]
                    dice.roll(keep_indices)
                    break
                else:
                    print("Invalid input. Enter positions 1-5")

        #Breaks the 2 reroll loop and goes right to assign points a lil further down
        if hold.strip().lower() == "finish":
            break

        #shows how many rolls and final dice value to be assigned
        print(f"Roll {reroll + 2}: {dice.values}")

    assign_points(dice, card)

#assighnes points to an open catagory
def assign_points(dice, card):
    
    print(card.get_open_categories())
    while True:
        #standardize inputs
        choice = input("where would you like to assign your points? ").strip().lower().replace(" ", "_")
        try:
            points = card.record_score(choice, dice.values)
            print(f"Scored {points} points in {choice} \nTotal score: {card.total_score()}")
            break
        #catches invalad catagories or already full catagories
        except ValueError as e:
            print(e)

if __name__ == "__main__": 
    play_game()