
def sum_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_numbers(n - 1)


number = 5
print("Sum:", sum_numbers(number))
