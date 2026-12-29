# Q5. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.

from functools import reduce

Maximum = lambda No1, No2 : No1 if No1 > No2 else No2

MaximumOfList = lambda data : reduce(Maximum, data)

def Main():
    Count = int(input("How many numbers : "))
    Values = list()

    for i in range(Count):
        value = int(input("Enter number : "))
        Values.append(value)

    Result = MaximumOfList(Values)
    
    print("Maximum element of list is :", Result)

if __name__ == "__main__":
    Main()