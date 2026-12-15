son=int(input("Son kiriting: "))

if son<=1:
    print("Tub son emas")
else:
    for i in range(2, son):
        if son%i==0:
            print("Tub son emas")
            break
    else:
        print("Tub son")