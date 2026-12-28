Multiplication = lambda iNo1, iNo2 : iNo1 * iNo2

def main():
    iRet = 0
    iValue1 = int(input("Enter first number : "))
    iValue2 = int(input("Enter Second number : "))

    iRet = Multiplication(iValue1, iValue2)

    print("Multiplication is : ",iRet)
if __name__ == "__main__":
    main()