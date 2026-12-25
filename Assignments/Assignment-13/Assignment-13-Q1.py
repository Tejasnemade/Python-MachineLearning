# Q1. Write a program which accepts length and width of rectangle and prints area.

def AreaOfRectangle(length, width):
    Area = length * width
    print("Area is : ", Area)

def Main():
    length = int(input("Enter a length : "))  
    width = int(input("Enter a width : "))    
    AreaOfRectangle(length, width)

if __name__ == "__main__":
    Main() 