# Write a function named has_duplicates(numbers) that returns True 
# if any number appears more than once and False otherwise.

def has_duplicates(numbers):
    seen = []

    for num in numbers:
        if num in seen:
            return True
        else:
            seen.append(num)
    return False

print(has_duplicates([1, 2, 3, 2]))
print(has_duplicates([1, 2, 3, 4]))
print(has_duplicates([]))
