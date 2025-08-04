from abc import ABC, abstractmethod
import math

# 1. Shape area calculator with inheritance

class Shape(ABC):
    """
    Abstract base class for geometric shapes.
    Requires subclasses to implement the area() method.
    """
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    """
    Represents a rectangle defined by its width and height.
    Calculates area as width * height.
    """
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height}, area={self.area()})"

class Circle(Shape):
    """
    Represents a circle defined by its radius.
    Calculates area as pi * radius^2.
    """
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def __str__(self):
        return f"Circle(radius={self.radius}, area={self.area():.2f})"

# Print docstrings
print(Rectangle.__doc__)
print(Circle.__doc__)

# Create a list of shapes
shapes = [
    Rectangle(3, 4),
    Circle(2),
    Rectangle(5, 6),
    Circle(1)
]

# Print info and count types
rect_count = 0
circle_count = 0
for shape in shapes:
    print(shape)
    if isinstance(shape, Rectangle):
        rect_count += 1
    elif isinstance(shape, Circle):
        circle_count += 1

print(f"Rectangles: {rect_count}, Circles: {circle_count}")

# 2. Bank account with encapsulation

class BankAccount:
    """
    Represents a bank account with encapsulated balance.
    Allows deposits and withdrawals with validation.
    """
    def __init__(self, initial_balance=0):
        self._balance = 0
        self.balance = initial_balance  # Use setter for validation

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount

# Test BankAccount
account = BankAccount(100)
print(f"Initial balance: {account.balance}")
account.deposit(50)
print(f"After deposit: {account.balance}")
account.withdraw(30)
print(f"After withdrawal: {account.balance}")

try:
    account.withdraw(1000)
except ValueError as e:
    print(f"Error: {e}")

try:
    account.balance = -10
except ValueError as e:
    print(f"Error: {e}")

# 3. Notification system with polymorphism

class EmailNotification:
    """
    Sends notifications via email.
    """
    def send(self, message):
        print(f"Email: {message}")

class SMSNotification:
    """
    Sends notifications via SMS.
    """
    def send(self, message):
        print(f"SMS: {message}")

def send_bulk(notifiers, message):
    for notifier in notifiers:
        notifier.send(message)

# Demonstrate duck typing
notifiers = [EmailNotification(), SMSNotification()]
send_bulk(notifiers, "Hello, this is a notification!")