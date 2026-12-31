def ChkNum(a):
    if a%2==0:
        print("Even")

    else:
        print("Odd")

def main():
    q=int(input("Enter a number"))
    ChkNum(q)

if __name__=="__main__":
    main()