
def list_sum(numbers):
    if len(numbers) == 0:
        return 0
    else:
        return numbers[0] + list_sum(numbers[1:])


numbers = [2, 4, 6, 8]
print("Sum:", list_sum(numbers))
