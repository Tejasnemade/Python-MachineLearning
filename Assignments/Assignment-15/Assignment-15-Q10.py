# Q10. Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

CheckEven = lambda no: no % 2 == 0

CountEven = lambda data: len(list(filter(CheckEven, data)))

def Main():
    Count = int(input("How many numbers: "))
    Values = list()

    for _ in range(Count):
        Value = int(input("Enter number: "))
        Values.append(Value)

    Result = CountEven(Values)

    print("Count of even numbers is:", Result)


if __name__ == "__main__":
    Main()