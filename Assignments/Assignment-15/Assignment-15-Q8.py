# Q8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3
# and 5.

CheckDivisible = lambda no: no % 3 == 0 and no % 5 == 0

DivisibleList = lambda data: list(filter(CheckDivisible, data))

def main():
    Count = int(input("How many numbers: "))
    Values = list()

    for i in range(Count):
        Value = int(input("Enter number: "))
        Values.append(Value)

    Result = DivisibleList(Values)

    print("Numbers divisible by both 3 and 5:", Result)


if __name__ == "__main__":
    main()