h=int(input("Quduq chuqurligi: "))
u=int(input("Kundizi qancha masofa ko'tarilishi: "))
d=int(input("Kechasi qancha masofaga sho'g'ishi"))

sum=0
kun=0
while sum<h:
    sum+=u
    kun+=1
    if sum>=h:
        print("Qurbaqa chiqdi: ")
        break
    else:
        sum-=d
print(kun)
    