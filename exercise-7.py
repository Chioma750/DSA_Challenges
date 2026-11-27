# Write a function named reverse_list(items) that returns the elements of a list in reverse order.

def reverse_list(items):
    result = []

    for i in range(len(items) -1, -1, -1):
        result.append(items[i])
    return result

print(reverse_list([1, 2, 3, 4]))
print(reverse_list(["a", "b", "c"]))
print(reverse_list([5]))
