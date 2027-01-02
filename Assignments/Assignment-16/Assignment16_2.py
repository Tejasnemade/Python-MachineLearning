# Q2. Write a program which contains one function named as ChkNum() which accept one parameter as number. If number is even then
# it should display "Even number" otherwise display "Odd number" on console.
# Input : 11            Output : Odd number
# Input : 8             Output : Even number 

def ChkNum(No):
    if No % 2 == 0:
        print("Even number")
    else:
        print("Odd number")    


def Main():
    Value = int(input("Enter a number : "))
    ChkNum(Value)

if __name__ == "__main__":
    Main()