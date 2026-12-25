def Display(no):
    Data = range(no, 0, -1)
    return Data

def main():
    no = int(input("Enter Number: "))
    for i in Display(no):
        print(i)

if __name__ == "__main__":
    main()