def Area(iLength, iWidth):
    iAns = iLength * iWidth
    return iAns

def main():
    iValue1 = int(input("Enter Length: "))
    iValue2 = int(input("Enter Width: "))

    iRet = Area(iValue1, iValue2)
    print("Area of Rectangle is :",iRet)

if __name__ == "__main__":
    main()