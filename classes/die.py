import random

class Die:
	def __init__(self, face):
		self.face = face

	def roll(self):
		self.face = random.randint(1, 6)

	def __str__(self):
		return f"Face: {self.face}"	


# Creating one Die object
die1 = Die(1)
die1.roll()
# print(die1)


# Creating a list of Die objects:
dice = [Die(1), Die(3), Die(5)]

# Two ways to iterate over the list:
# Foreach loop:
for die in dice:
	die.roll()
	print(die.face)

print()

# Iterate using indices:
for j in range(len(dice)):
	dice[j].roll()
	print(dice[j].face)
