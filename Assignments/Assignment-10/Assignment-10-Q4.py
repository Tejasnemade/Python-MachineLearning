# Q4. Write a program which accepts one number and prints all even numbers till that number.
# Input: 10
# Output: 2 4 6 8 10


def EvenNumbers(No1):
    for i in range(1, No1+1):
        if i % 2 == 0:
            print(i, end=" ")

def Main():
    Value = int(input("Enter a number : "))    
    EvenNumbers(Value)

if __name__ == "__main__":
    Main() 