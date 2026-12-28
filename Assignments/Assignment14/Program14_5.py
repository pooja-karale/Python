Even = lambda iNo : (iNo % 2 == 0)

def main():
    iRet = 0
    iValue = int(input("Enter the number :"))

    iRet = Even(iValue)

    if (iRet == True):
        print("Number is Even")
    
    else:
        print("Number is odd")
    
if __name__ == "__main__":
    main()