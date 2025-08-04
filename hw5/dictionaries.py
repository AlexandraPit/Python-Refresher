# 1. Are two words anagrams? (using dictionaries)
word1 = "listen"
word2 = "silent"

def letter_count(word):
    d = {}
    for letter in word:
        d[letter] = d.get(letter, 0) + 1
    return d

dict1 = letter_count(word1)
dict2 = letter_count(word2)

print("Are anagrams?", dict1 == dict2)

# Modify one dictionary (delete one letter)
dict1.pop('l')
print("After deleting 'l' from dict1:")
print("dict1:", dict1)
print("dict2:", dict2)

print("\n" + "-"*40 + "\n")

# 2. Invert a dictionary with duplicate values
grades = {"Alice": "A", "Bob": "B", "Charlie": "A", "Diana": "C"}
inverted = {}
for k, v in grades.items():
    inverted.setdefault(v, []).append(k)
print("Inverted grades:", inverted)

print("\n" + "-"*40 + "\n")

# 3. Set analysis for conference attendees
testing = {"Ana", "Bob", "Charlie", "Diana"}
development = {"Charlie", "Eve", "Frank", "Ana"}
devops = {"George", "Ana", "Bob", "Eve"}

# Attendees who attended all three sessions
all_three = testing & development & devops
print("Attended all three:", all_three)

# Attendees who attended only one session
only_one = (
    (testing - development - devops) |
    (development - testing - devops) |
    (devops - testing - development)
)
print("Attended only one session:", only_one)

# Check if all testing attendees are also in devops
print("All testing in devops?", testing <= devops)

# All unique attendees, sorted alphabetically
all_attendees = sorted(testing | development | devops)
print("All unique attendees:", all_attendees)

# Copy and clear development set
dev_copy = development.copy()
development.clear()
print("Development after clear:", development)
print("Copy of development:", dev_copy)

print("\n" + "-"*40 + "\n")

# 4. Create data with comprehensions

# List of squares from 1 to 10
squares = [x**2 for x in range(1, 11)]
print("Squares 1-10:", squares)

# Set of numbers divisible by 7 between 1 and 50
div7 = {x for x in range(1, 51) if x % 7 == 0}
print("Divisible by 7 (1-50):", div7)

# Dictionary of students who passed (>= 60)
score = {"Alice": 85, "Bob": 59, "Charlie": 92}
passed = {k: v for k, v in score.items() if v >= 60}
print("Students who passed:", passed)

# Nested dictionary comprehension for weekly attendance
students = ["Michael", "David", "Liza"]
weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri"]
attendance = {
    name: {day: (day in ["Mon", "Wed"]) for day in weekdays}
    for name in students
}
print("Weekly attendance log:", attendance)