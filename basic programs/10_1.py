#Factorial using recursion and iteration

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


num = 5
print("Recursive factorial of", num, "is", factorial(num))