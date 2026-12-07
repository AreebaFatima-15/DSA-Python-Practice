
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)
number = 5
print("Factorial:", factorial(number))
#Time complexity: O(n)
#Space complexity: O(n) due to recursive calls
