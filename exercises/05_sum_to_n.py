"""Calculate the sum of integers from 1 through n using a loop."""
n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer (at least 1).")
else:
    total = 0
    for value in range(1, n + 1):
        total += value
    print(f"Sum from 1 to {n} = {total}")
