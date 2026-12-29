# Q2. Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.

CheckEven = lambda No : No % 2 == 0

Evenlist = lambda data : list(filter(CheckEven, data))

def Main():
    Count = int(input("How many numbers : "))
    Values = list()

    for i in range(Count):
        value = int(input("Enter number : "))
        Values.append(value)

    Result = Evenlist(Values)
    
    print("List of Even numbers is :", Result)

if __name__ == "__main__":
    Main()