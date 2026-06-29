h=100
v=0

while h>0:
    while True:
        t = int(input("\ntormozlanishni kiriting (1-10): "))
        if t<1 or t>10:
            print("xato!")
        else:
            break   
            
    v+=10
    v-=t
    h-=v
    print(f"{h}-balandlik,  {v}-tezlik")
    
if v>15:
    print("\nkema quladi!")
else:
    print("\nkema qondi")