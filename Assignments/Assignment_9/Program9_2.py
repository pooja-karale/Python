def ChkGreater(No1, No2):

    if(No1 > No2):
        print(No1, "is greater")

    else:
        print(No2,"is greater")
    

def main():
    x = int(input("Enter First number : "))
    y = int(input("Enter Second number : "))

    ChkGreater(x,y)

if __name__ == "__main__":
    main()