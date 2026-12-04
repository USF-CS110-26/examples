def bubble_sort(numbers):
	n = len(numbers)
	for i in range(n-1):
		for j in range(n - 1, i, -1):
			if numbers[j] < numbers[j-1]:
				tmp = numbers[j]
				numbers[j] = numbers[j-1]
				numbers[j-1] = tmp

numbers = [7, 3, 2, 9, 1]
bubble_sort(numbers)
print(numbers)