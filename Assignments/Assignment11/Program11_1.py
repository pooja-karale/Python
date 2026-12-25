def ChkPrime(iNo):

    count = 0

    for i in range(1, iNo + 1):
        if iNo % i == 0:
            count = count + 1

    if count == 2:
        print("Prime Number")
    else:
        print("Not Prime Number")

def main():
    
    iValue = int(input("Enter the number :"))

    ChkPrime(iValue)

if __name__ == "__main__":
    main()