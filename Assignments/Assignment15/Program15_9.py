from functools import reduce

Product = lambda A,B : A + B

def main():

    Data = [10,20,30,40]

    RData = reduce(Product,Data)
    print("Product of all element : ",RData)
    
if __name__ == "__main__":
    main()