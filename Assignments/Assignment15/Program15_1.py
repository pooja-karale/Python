Square = lambda iNo : iNo ** 2

def main():
    Data = [2,3,4,5,6]

    print("Numbers are :",Data)

    MData = list(map(Square,Data))
    print("Square of numbers :",MData)

if __name__ == "__main__":
    main()