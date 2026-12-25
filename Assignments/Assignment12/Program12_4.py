def Check(no):
    return no > 0

def Display(no):
    Data = filter(Check, range(1, no+1))
    for i in Data:
        print(i)

def main():
    no = int(input("Enter Number: "))
    Display(no)

if __name__ == "__main__":
    main()