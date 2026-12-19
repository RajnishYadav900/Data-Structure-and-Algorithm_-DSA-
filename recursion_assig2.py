def sumofdigits(n):
    if n == 0:
        return 0
    return n % 10 + sumofdigits(n // 10)
number = int(input("Enter a number:"))
print("Sum of digits = ",sumofdigits(number))
