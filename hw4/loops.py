# 1. Currency conversion with unpacking and f-strings
data = [
    (100, 'USD', 'EUR', 0.83),
    (100, 'USD', 'CAD', 1.27),
    (100, 'CAD', 'EUR', 0.65)
]

for amount, currency, target_currency, exchange_rate in data:
    converted = int(amount * exchange_rate)
    print(f"{amount} {currency} = {converted} {target_currency}")

print()

# 2. Sum of odd numbers (using a for loop)
odd_sum = 0
for i in range(1, 101, 2):
    odd_sum += i
print(f"Sum of odd numbers from 1 to 100: {odd_sum}")

print()

# 3. Number guessing game (using while loop)
secret_number = 7
attempts = 3
count = 0
while count < attempts:
    guess = int(input("Guess the secret number: "))
    if guess == secret_number:
        print("Congratulations! You guessed the correct number.")
        break
    count += 1
else:
    print("Sorry, you did not guess the number in time.")

print()

# 4. Enumerate list items with index
fruits = ['apple', 'banana', 'cherry', 'date']
for idx, fruit in enumerate(fruits, start=1):
    print(f"{idx}: {fruit} ({len(fruit)} letters)")

print()

# 5. Mutate the data
data = [
    ['2021-01-01', 20, 10],
    ['2021-01-02', 20, 18],
    ['2021-01-03', 10, 10],
    ['2021-01-04', 102, 100],
    ['2021-01-05', 45, 25]
]

for row in data:
    diff = row[1] - row[2]
    row.insert(1, diff)

# Find the date with the largest difference
max_diff = -float('inf')
max_date = ''
for row in data:
    if row[1] > max_diff:
        max_diff = row[1]
        max_date = row[0]

print(f"The largest difference was on {max_date}")