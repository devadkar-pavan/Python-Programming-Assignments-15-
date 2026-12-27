Maximum = lambda A, B : A if (A > B) else B

def main():
    No1 = 10
    No2 = 20

    print("First number : ", No1)
    print("Second number : ", No2)

    Ret = Maximum(No1, No2)

    print("Maximum number : ", Ret)

if __name__ == "__main__":
    main()