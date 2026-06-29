n=int(input("Shahar aholisini kiriting: "))
k=int(input("1 ta zombi 1 kunda nechta odamni zombiga aylantiradi: "))

odam=1  
kun=0

while n>=odam:
    odam*=(1+k)  
    kun+=1
    
    if odam>n:
        print(f"{kun}-kunda {odam} ta odam zombi bo'ldi.")
        break
    
    print(f"{kun}-kunda {odam} ta odam zombi bo'ldi.")

print(kun)