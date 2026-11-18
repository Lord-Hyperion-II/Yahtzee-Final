import random

#
class Dice:
    def __init__(self):
        #5 dice for a full game
        self.values = [0] * 5

    def roll(self, keep_indices=None):
        if keep_indices is None:
            keep_indices = []

        for i in range(5):
            if i not in keep_indices:
                self.values[i] = random.randint(1,6)

        pass

cup = Dice()
cup.roll    