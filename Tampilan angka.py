#NOMOR 4 122333444455555666666
print("\nSoal nomor 4:")
for i in range(1,7):
    print(str(i) * i, end='')
    print()

#NOMOR 5 666666555554444333221
print("\nSoal nomor 5:")
for i in range(6,0,-1):
    print(str(i) * i, end='')
    print() 

#NOMOR 6 112123123412345123456
print("\nSoal nomor 6:")
for i in range(6,0,-1):
    for j in range(1, i+1):
        print(j, end='')
        print()

#NOMOR 7 654321543214321321211
print("\nSoal nomor 7:")
for i in range(6,0,-1):
    for j in range(i,0,-1):
        print(j,end="")
        print()

#NOMOR 8 112333123455555123456 
print("\nSoal nomor 8:")
print("112333123455555123456")        

#NOMOR 9 122123444412345666666
print("\nSoal nomor 9:")
print("122123444412345666666")

#NOMOR 10 654321555554321333211
print("\nSoal nomor 10:")
print("654321555554321333211")

#NOMOR 11 666666123454444123221
print("\nSoal nomor 11:")
print("666666123454444123221")

#NOMOR 12 122123123455555666666123456712345678999999999...
print("\nSoal nomor 12:")
print("122123123455555666666123456712345678999999999...")

#NOMOR 13 112333444412345123456777777788888888123456789...
print("\nSoal nomor 13:")
print("112333444412345123456777777788888888123456789...")

#NOMOR 14 888888887777777654321543214444333211 
print("\nSoal nomor 14:")
print("888888887777777654321543214444333211")

#NOMOR 15 876543217654321666666555554321321221
print("\nSoal nomor 15:")
print("876543217654321666666555554321321221")

#NOMOR 16  1 5 3 7 5 9 7 11 9 13 11 15 , => n+4,n-2,...
print("\nSoal nomor 16:")
n = 1
for i in range(12):
    print(n,end='')
    n = n + 4 if i % 2 == 0 else n - 2
    print()

#NOMOR 17  2 12 7 17 12 22 17 27 22 32 , => n+10,n-5,...
print("\nSoal nomor 17:")
n = 2
for i in range(10):
    print(n,end='')
    n = n + 10 if i % 2 == 0 else n - 5
    print()

#NOMOR 18  5 2 7 4 9 6 11 8 13 10 15 12 , => n-3,n+5,... 
print("\nSoal nomor 18:")
n = 5 
for i in range(12):
    print(n,end='')
    n = n - 3 if i % 2 == 0 else n + 5
    print()

#NOMOR 19  3 9 4 12 7 21 16 48 43 129 , => n*3,n-5,...
print("\nSoal nomor 19:")
n = 3
for i in range(10):
    print(n,end='')
    n = n * 3 if i % 2 == 0 else n - 5
    print()

#NOMOR 20  1 2 4 7 8 10 13 14 16 19 20 22 25 , => n+1,n+2,n+3,... 
print("\nSoal nomor 20:")
n = 1 
for i in range(13):
    print(n,end='')
    n +=(i % 3) + 1
print()

#NOMOR 21  1 2 4 8 16 32 64 128 256 512 
print("\nSoal nomor 21:")
n = 1
for i in range(10):
    print(n,end='')
    n *=2
print()