yigindi=0
sanoq=0

while True:
    son=int(input("Son kiriting (0 - to'xtatish): "))

    if son==0:
        break

    yigindi+=son
    sanoq+=1

print("Sonlar yig'indi:", yigindi)
print("Kiritilgan sonlar soni:", sanoq)