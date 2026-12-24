def EvenNumber(iNo):
    
    for i in range(1,iNo + 1):
        if (i % 2 == 0):
            print(i)

def main():
    iValue = int(input("Enter the number : "))

    EvenNumber(iValue)

if __name__ == "__main__":
    main()