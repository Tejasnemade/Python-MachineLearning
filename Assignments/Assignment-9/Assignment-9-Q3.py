# Q3. Write a program which accepts one number and prints square of that number.
# Input: 5
# Output: 25

def Square(No1):
    Ans = No1 * No1
    print(Ans)

def Main():
    Value = int(input("Enter a number : "))    
    Square(Value)

if __name__ == "__main__":
    Main()    