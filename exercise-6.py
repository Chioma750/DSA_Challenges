# Write a function named find_number(numbers, target) that searches for target.
# Return its index if it exists. Return -1 if it does not exist.
# If the target appears more than once, return the index of its first occurrence.

def find_number(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i

    return -1

print(find_number(numbers = [10, 25, 30, 45], target = 30))
print(find_number(numbers = [5, 8, 5, 9], target = 5))
print(find_number( numbers = [10, 20, 30], target = 99))
