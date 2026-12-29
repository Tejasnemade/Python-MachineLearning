# Q6. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.

from functools import reduce

Minimum = lambda No1, No2 : No1 if No1 < No2 else No2

MinimumOfList = lambda data : reduce(Minimum, data)

def Main():
    Count = int(input("How many numbers : "))
    Values = list()

    for i in range(Count):
        Value = int(input("Enter number : "))
        Values.append(Value)

    Result = MinimumOfList(Values)
    
    print("Minimum element of list is :", Result)

if __name__ == "__main__":
    Main()