n = int(input("Enter the value of n: "))
armstrong_numbers = []

for number in range(1, n + 1):
    num_str = str(number)
    num_digits = len(num_str)
    armstrong_sum = sum(int(digit) ** num_digits for digit in num_str)
    
    if armstrong_sum == number:
        armstrong_numbers.append(number)

print("Armstrong numbers up to", n, "are:", armstrong_numbers)
