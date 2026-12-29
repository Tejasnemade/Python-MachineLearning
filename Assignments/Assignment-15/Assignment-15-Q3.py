# Q3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

CheckOdd = lambda No : No % 2 != 0

Oddlist = lambda data : list(filter(CheckOdd, data))

def Main():
    Count = int(input("How many numbers : "))
    Values = list()

    for i in range(Count):
        value = int(input("Enter number : "))
        Values.append(value)

    Result = Oddlist(Values)
    
    print("List of Odd numbers is :", Result)

if __name__ == "__main__":
    Main()