from functools import reduce

Maximum  = lambda iNo1,iNo2  : iNo1 if iNo1 > iNo2 else iNo2

def main():
    Data = [1,2,8,4,5]

    RData = reduce(Maximum,Data)
    print("Maximum from all elements is  : ",RData)


if __name__ == "__main__":
    main()