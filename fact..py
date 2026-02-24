def fact(n):
    if n < 0:
        print("Factorial is undefined for negative numbers.")
    elif n == 0:
        print("The factorial of 0 is 1.")
    else:
        fact = 1
        for i in range(1, n + 1):
            fact *= i
    return fact
num = int(input("Enter a non-negative integer to calculate its factorial: "))
factorial = fact(num)
print(factorial)
