# Q9. Write a lambda function using reduce() which accepts a list of numbers and returns the produnt of all elements.

from functools import reduce

Multiply = lambda no1, no2: no1 * no2

ProductOfList = lambda data: reduce(Multiply, data)

def Main():
    Count = int(input("How many numbers: "))
    Values = list()

    for i in range(Count):
        Value = int(input("Enter number: "))
        Values.append(Value)

    Result = ProductOfList(Values)

    print("Product of elements of list is:", Result)


if __name__ == "__main__":
    Main()