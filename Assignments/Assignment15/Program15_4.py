from functools import reduce

Addition  = lambda iNo1,iNo2  : iNo1 + iNo2

def main():
    Data = [1,2,3,4,5]

    RData = reduce(Addition,Data)
    print("Addition of all elements : ",RData)


if __name__ == "__main__":
    main()