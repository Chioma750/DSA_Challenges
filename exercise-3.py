# Write a function named list_sum(numbers) that calculates 
# and returns the total of all numbers in a list.

def list_sum(numbers):
    total = 0

    for num in numbers:
        total += num
    return total

print(list_sum([2, 4, 6, 8]))
print(list_sum( [-5, 10, -2]))
