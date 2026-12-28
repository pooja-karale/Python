Cube = lambda iNo : iNo ** 3

def main():
    iRet = 0
    iValue = int(input("Enter the number :"))

    iRet = Cube(iValue)
    print("Cube :",iRet)

if __name__ == "__main__":
    main()