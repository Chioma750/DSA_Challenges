# Write a function named move_zeros(numbers) that returns a list where all 
# zeros have been moved to the end while keeping the other numbers in their 
# original order.

def move_zeros(numbers):
    result = []

    for num in numbers:
        if num != 0:
            result.append(num)

    zero_count = numbers.count(0)

    for i in range(zero_count):
        result.append(0)
    return result

print(move_zeros([0, 1, 0, 3, 12]))
print(move_zeros( [1, 2, 3]))
print(move_zeros([0, 0, 5]))
