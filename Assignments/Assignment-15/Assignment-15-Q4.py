# Q4. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

from functools import reduce

Addition = lambda No1, No2 : No1 + No2

AdditionOfList = lambda data : reduce(Addition, data)

def Main():
    Count = int(input("How many numbers : "))
    Values = list()

    for i in range(Count):
        value = int(input("Enter number : "))
        Values.append(value)

    Result = AdditionOfList(Values)
    
    print("Addition of elements of list is :", Result)

if __name__ == "__main__":
    Main()