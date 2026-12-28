CountEven  = lambda iNo : iNo % 2 ==0

def main():
    Result = 0
    Data = [1,2,3,4,5,6,7,8,9]
    Result = list(filter(CountEven,Data))

    print("Even numbers are : ",Result)

    Result = len(Result)
    
    print("Number of even numbers : ",Result)
    

if __name__ == "__main__":
    main()