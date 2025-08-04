
def is_leap_year(year):
    """Check if a year is a leap year."""
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False
    

def is_positive(n):
    print("Positive" if n > 0 else "Negative")

def check_booleans():
    x=5
    y=0
    z=-3
    print("All three are greater than zero:", x > 0 and y > 0 and z > 0)
    print("At least one is equal to zero:", x == 0 or y == 0 or z == 0)
    print("None of the numbers are negative:", not (x < 0 or y < 0 or z < 0))

def convesion():
    x=100
    y=-30
    z=0
    print("x to float:", float(x))
    print("y to float:", float(y))
    print("z to float:", float(z))
    print("x to boolean:", bool(x))
    print("y to boolean:", bool(y))
    print("z to boolean:", bool(z))

if __name__ == "__main__":
    year = 2024
    print(f"Is {year} a leap year? {is_leap_year(year)}")
    
    n = 10
    is_positive(n)
    
    check_booleans()
    
    convesion()