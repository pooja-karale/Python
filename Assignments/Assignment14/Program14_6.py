Odd = lambda iNo : (iNo % 2 == 1)

def main():
    iRet = 0
    iValue = int(input("Enter number :"))

    iRet = Odd(iValue)

    if(iRet == True):
        print("Number is Odd")

    else:
        print("Number is Even")

if __name__ == "__main__":
    main()