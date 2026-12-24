def Sum(iNo):

    Sum = 0

    for i in range(1,iNo +1):
        Sum = Sum + i

    return Sum

def main():
    iValue = int(input("Enter the number : "))

    iRet = Sum(iValue)

    print("Sum is : ",iRet)

if __name__ == "__main__":
    main()