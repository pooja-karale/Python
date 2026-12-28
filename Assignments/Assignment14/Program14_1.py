Square = lambda iNo : iNo * 2

def main():
    iRet = 0
    iValue = int(input("Enter the number :"))

    iRet = Square(iValue)
    print("Square :",iRet)

if __name__ == "__main__":
    main()