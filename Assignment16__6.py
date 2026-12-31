def NumChk(num):
    if num>0:
        print("Positive")
    elif num==0:
        print("Zero")
    else:
        print("negative")


def main():
    x=int(input("Enter number"))
    NumChk(x)

if __name__=="__main__":
    main()