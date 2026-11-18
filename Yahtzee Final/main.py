from dice import Dice
from scorecard import Scorecard, calculate_score

def play_game():
    dice = Dice()
    card = Scorecard()

    for round_num in range(1, 14):
        print(f"\n--- Round {round_num} of 13 ---")
        turn(dice, card)

    print("Game finished, final score\n", card.total_score())

def turn(dice, card):
    print(card.get_open_categories())
    print("First roll:")
    dice.roll()
    print(dice.values)

    for reroll in range(2):
        while True:
            print("What die values (based on positions 1-5) would you like to hold onto?" \
            "\nType ""All"" to reroll all or ""Finish"" to assighn points")
            hold = input().strip()
            if hold == "exit":
                raise SystemExit("Exiting Game...")
            if hold.strip().lower() == "finish":
                break
            elif hold.strip().lower() == "all":
                dice.roll()
                break
            else:
                parts = hold.split()
                print(parts)
                if parts and all(x in ['1', '2', '3', '4', '5'] for x in parts):
                    keep_indices = [int(x) -1 for x in hold.split() if x in ["1", "2", "3", "4", "5"]]
                    dice.roll(keep_indices)
                    break
                else:
                    print("Invalid input. Enter positions 1-5")

        if hold == "finish":
            break

        print(f"Roll {reroll + 2}: {dice.values}")

    print("Final result. assign points\n", card.get_open_categories())
    assign_points(dice, card)


def assign_points(dice, card):
    print("Where would you like to assign your points?")
    print(card.get_open_categories())
    while True:
        choice = input("where would you like to assign your points? ").strip().lower().replace(" ", "_")
        try:
            points = card.record_score(choice, dice.values)
            print(f"Scored {points} points in {choice} \nTotal score: {card.total_score()}")
            break
        except ValueError as e:
            print(e)

if __name__ == "__main__": play_game()