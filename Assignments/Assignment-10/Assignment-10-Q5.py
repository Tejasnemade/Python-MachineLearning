# Q5. Write a program which accepts one number and prints all odd numbers till that number.

def OddNumbers(No1):
    for i in range(1, No1+1):
        if i % 2 != 0:
            print(i, end=" ")

def Main():
    Value = int(input("Enter a number : "))    
    OddNumbers(Value)

if __name__ == "__main__":
    Main() 