# Q4. Write a program which accepts one number and prints cube of that number.

def Cube(No1):
    Ans = No1 * No1 * No1
    print(Ans)

def Main():
    Value = int(input("Enter a number : "))    
    Cube(Value)

if __name__ == "__main__":
    Main()    