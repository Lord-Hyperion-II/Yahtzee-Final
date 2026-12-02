#import counter for ease of use
from collections import Counter

#category for the scores, dice for dice pure rules bit making sure its valid
def calculate_score(category, dice):
    #builds a frequencey dictionary of dice faces
    counts = Counter(dice)

    if category == "ones":
        return counts[1] * 1
    elif category == "twos":
        return counts[2] * 2
    elif category == "threes":
        return counts[3] * 3
    elif category == "fours":
        return counts[4] * 4
    elif category == "fives":
        return counts[5] * 5
    elif category == "sixes":
        return counts[6] * 6

    if category == "three_of_a_kind":
        if max(counts.values()) >= 3:
            return sum(dice)
        return 0
        
    if category == "four_of_a_kind":
        if max(counts.values()) >= 4:
            return sum(dice)
        return 0
    
    if category == "yahtzee":
        if max(counts.values()) == 5:
            return 50
        return 0

    if category == "full_house":
        if sorted(counts.values()) == [2,3]:
            return 25
        return 0

    #last chance
    if category == "chance":
        return sum(dice)

    #straights 
    if category == "small_straight":
        sorted_dice = set(dice)
        if {1, 2, 3, 4} <= sorted_dice or {2, 3, 4, 5} <= sorted_dice or {3, 4, 5, 6} <= sorted_dice:
            return 30
        else:
            return 0
    elif category == "large_straight":
        sorted_dice = set(dice)
        if sorted_dice == {1, 2, 3, 4, 5} or sorted_dice == {2, 3, 4, 5, 6}:
            return 40
        return 0
    return 0

#takes all the catagories and imposes single use catagory rules
class Scorecard:
    #maping all catagories to none before filled
    def __init__(self):
        self.scores = {
            "ones": None, "twos": None, "threes": None, "fours": None, "fives": None, "sixes": None,
            "three_of_a_kind": None, "four_of_a_kind": None, "full_house": None,
            "small_straight": None, "large_straight": None, "yahtzee": None, "chance": None
        }

    def get_open_categories(self):
        return [category for category, val in self.scores.items() if val is None]

    def record_score(self, category, dice):
        
        if category in self.get_open_categories():
            points = calculate_score(category, dice)
            self.scores[category] = points
            return points
        else:
            raise ValueError(f"{category}, Is no longer avalible For scoring or invalid")

    def total_score(self):
        num_cats = ["ones", "twos", "threes", "fours", "fives", "sixes"]
        num_cats_sum = sum(self.scores[c] for c in num_cats if self.scores[c] is not None)
        bonus = 35 if num_cats_sum >= 63 else 0
        return sum(v for v in self.scores.values() if v is not None) + bonus

#testing code
if __name__ == "__main__":

    print ("Sixes (expect 18): ", calculate_score("sixes", [6, 2, 6, 1, 6]))
    print ("3 of a kind (expect 19): ", calculate_score("three_of_a_kind", [4, 4, 4, 2, 5]))
    print ("4 of a kind (expect 17): ", calculate_score("four_of_a_kind", [3, 3, 3, 3, 5]))
    print ("Full House (expected 25): ", calculate_score("full_house", [2, 2, 5, 5, 5]))
    print ("Small Straight (expect 30): ", calculate_score("small_straight", [1, 2, 3, 4, 6]))
    print ("Small Straight (expect 30): ", calculate_score("large_straight", [2, 3, 4, 5, 6]))
    print ("Yahtzee (expect 50): ", calculate_score("yahtzee", [5, 5, 5, 5, 5]))
    print ("Chance (expect 15): ", calculate_score("chance", [1, 2, 3, 4, 5]))
    print ("failed Yahtzee (expect 0): ", calculate_score("yahtzee", [5, 5, 5, 5, 1]))

    card = Scorecard()
    card.record_score("full_house", [3, 3, 5, 5, 5])
    print("Card total score (expected 25): ", card.total_score())
    print("Expected 12: ", len(card.get_open_categories()))
    try:
        card.record_score("full_house", [2, 2, 4, 4, 4])
    except ValueError as err:
        print("Cought dupicate category error as expected:", err)