limit = int(input("\nMasukkan batas maksimum fibonacci:"))
a,b,=0,1
print(a,b,end='')
while True:
    c=a+b
    if c > limit:
        break
    print(c,end='')
    a,b=b,c
    print()