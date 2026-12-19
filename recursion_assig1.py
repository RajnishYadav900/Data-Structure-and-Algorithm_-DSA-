def reverse(n):
    if n == 0:
        return 0
    print(n,end=" ")
    reverse(n - 1)

number = int(input("Enter a number: "))
print("Reverse number order:")
reverse(number)
