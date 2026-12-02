import random

#
class Dice:
    def __init__(self):
        #5 dice for a full game, repeats [0] five times giving the indexes for later even if they are "valueless"
        self.values = [0] * 5

    #defaults to empty, fills keep indice index for later loop to check against
    def roll(self, keep_indices=None):
        if keep_indices is None:
            keep_indices = []

        #loop throhg all 5 die positions only rolling non index held die
        for i in range(5):
            if i not in keep_indices:
                self.values[i] = random.randint(1,6)

#testing
        #pass
#cup = Dice()
#cup.roll    