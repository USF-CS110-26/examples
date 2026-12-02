import random

class Die:
	def __init__(self, face):
		self.face = face

	def roll(self):
		self.face = random.randint(1, 6)

	def __str__(self):
		return f"Face: {self.face}"	

die1 = Die(1)
die1.roll()
print(die1)