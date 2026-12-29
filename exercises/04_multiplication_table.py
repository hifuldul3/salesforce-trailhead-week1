"""Print the multiplication table from 1 to 10."""
number = int(input("Enter an integer: "))
for multiplier in range(1, 11):
    print(f"{number} x {multiplier} = {number * multiplier}")
