# Q1. Write a lambda function using map() which accepts a list of numbers and return a list of squares of each number.

SquareOfNumber = lambda No : No * No

Squarelist = lambda data : list(map(SquareOfNumber, data))

def Main():
    Count = int(input("How many numbers : "))
    Values = list()

    for i in range(Count):
        value = int(input("Enter number : "))
        Values.append(value)

    Result = Squarelist(Values)
    
    print("List of Square numbers is :", Result)

if __name__ == "__main__":
    Main()