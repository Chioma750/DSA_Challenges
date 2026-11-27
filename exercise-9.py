# Write a function named first_duplicate(numbers) that returns the first
# number that appears more than once while moving from left to right.
# Return None if there are no duplicates.

def first_duplicate(numbers):
    seen = []

    for num in numbers:
        if num in seen:
            return num
        else:
            seen.append(num)
    return None 

print(first_duplicate([4, 7, 2, 7, 5, 4]))
print(first_duplicate([1, 2, 3, 4]))
print(first_duplicate([5, 5, 3]))
print(first_duplicate([]))
