def Area(radius):
    iAns = 0
    PI = 3.14
    
    iAns = PI * radius * radius
    return iAns

def main():
    iRet = 0 
    radius = float(input("Enter Radius: "))
    iRet = Area(radius)

    print("Area of Circle:", iRet)

if __name__ == "__main__":
    main()