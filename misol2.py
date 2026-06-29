balans=int(input("Balansni kiriting: "))
oli_sum=int(input("Olinadigan summani kiriting: "))

if balans/2>=oli_sum:
    print("chekisiz olinadi: ")
    # break
else:
    count=0
    while balans>=oli_sum:
        balans-=oli_sum
        balans*=2
        count+=1
    print(count)
    