# Q7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater 
# than 5.

CheckLength = lambda s: len(s) > 5

ListOfLongStrings = lambda data: list(filter(CheckLength, data))

def Main():
    Count = int(input("How many strings: "))
    Values = list()

    for i in range(Count):
        Value = input("Enter string: ")
        Values.append(Value)

    Result = ListOfLongStrings(Values)

    print("Strings with length greater than 5:", Result)


if __name__ == "__main__":
    Main()