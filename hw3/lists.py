numbers=[10,20,30,40,50]
def print_numbers(numbers):
    print("The first number is:", numbers[0])
    print("The last number is:", numbers[-1])
    print("the middle number is:", numbers[len(numbers)//2])
    numbers.append(60)
    print("After appending 60, the list is:", numbers)
    numbers.insert(1, 15)
    print("After inserting 15 at index 1, the list is:", numbers)
    numbers.remove(numbers[-1])
    print("Length of the list after removing the last element:", len(numbers))
    sorted_numbers = sorted(numbers)
    print("Sorted list:", sorted_numbers)

def change_sentence():
    sentence = "Python is fun because Python is powerful"
    print("Original sentence:", sentence)
    words = sentence.split()
    for i in range(len(words)):
        if words[i] == "Python":
            words[i] = "Programming"
    new_sentence = ' '.join(words)
    print("Modified sentence:", new_sentence)

def palindrome_check_slicing(word):
    """Check if a word is a palindrome using slicing."""
    return word == word[::-1]

def f_string_formatting():
    """Demonstrate f-string formatting."""
    name = "Alice"
    age = 30
    balance = 1234.56789
    membership_date = '2023-08-12'
    status = True
    # 1. Introduce the user
    print(f"My name is {name} and I am {age} years old.")
    # 2. Print the balance formatted as requested
    print(f"Balance: ${balance:>10.2f}")
    # 3. Print the membership date in YYYY-MM-DD format
    print(f"Membership Date: {membership_date}")
    # 4. Print the status as a boolean
    print(f"Active member: " "Yes" if status else "No")
if __name__ == "__main__":
    print_numbers(numbers)
    change_sentence()
    word = "radar"
    print(f"Is '{word}' a palindrome? {palindrome_check_slicing(word)}")
    f_string_formatting()

