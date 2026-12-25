# Q2. Write a program which accepts radius of circle and prints area of circle.

def AreaOfCircle(radius):
    PI = 3.14
    Area = PI * radius * radius
    print("Area is : ", Area)

def Main():
    redius = int(input("Enter a radius : "))  
    AreaOfCircle(redius)

if __name__ == "__main__":
    Main() 