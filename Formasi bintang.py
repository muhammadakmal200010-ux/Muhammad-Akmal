#NOMOR 1
print("\nPola 1:")
rows = 5
for i in range(rows * 2):
    print("*", end= " ")
print()
for i in range(rows):
    for j in range (rows - i):
        print("*", end= " ")
    for j in range (i * 2):
        print(" ", end= " ")
    for j in range (rows - i):
        print("*", end= " ")
    print()
    
#NOMMOR 2
print("\nPola 2:")
baris = 6
for i in range(1, baris + 1):
    print(' ' * (baris - i), end='')
    print('*' * (2 * i - 1))

#NOMOR 3
print("\nPola 3:")
baris = 3

for i in range(1, baris + 1):
    print('*' * i)

for i in range(1, baris + 1):
    print(' ' * (baris - i) + '*' * i)

#NOMOR 4
print("\nPola 4:")
baris = 5

for i in range(1, baris):
    print('*' * i + ' ' * ((baris - i) * 2) + '*' * i)
print('*')
print('*' * 11)

#NOMOR 5
print("\nPola 5:")
baris = 6
for i in range(baris):
    bintang = 11 -(2*i)
    spasi = i
    print(" " * spasi + "*" * bintang)

#NOMOR 6 
print("\nPola 6:")
baris = 3

for i in range(1, baris + 1):
    print(' ' * (baris - i) + '*' * i)

for i in range(1, baris + 1):
    print('*' * i)

#NOMOR 7
print("\nPola 7:")
for i in range(5, 0 ,-1):
    print(' ' * (5 - i) + '*' * i) 
for i in range(2, 6):
    print(' ' * (5 - i) + '*' * i)

#NOMOR 8
print("\nPola 8:")
rows = 6
for i in range(rows):
    print("0", end="")
    for j in range(rows):
        print("*", end="")
    print()
for i in range(rows + 1):
    print("0", end="")
print()    

# NOMOR 9
print("\nPola 9:")
blocks = 5
for i in range(blocks):
    print("*" * 10)
    print("0")
print("0" * 10)
print("0") 

#NOMOR 10 
print("\nPola 10:")
for i in range(5, 0, -1):
    print('*' * i) 
for i in range(2, 6):
    print('*' * i) 

#NOMOR 11
print("\nPola 11:")
rows = 5
cols = 10
print("0" * (cols + 1))
for i in range(rows):
    print ("0" + "*" * cols)

#NOMOR 12
print("\nPola 12:")
rows = 5
cols = 10
print("0" * 10)
print("0")
for i in range(rows):
    print("*" * cols)
    print("0")

#NOMOR 13
print("\nPola 13:")
rows = 6
cols = 7
for i in range(rows):
    zeros = i + 1
    stars = cols -zeros
    print("0" * zeros + "*" * stars)

#NOMOR 14
print("\nPola 14:")
print("*"*0+"*"+"0"*6)
print("*"*1+"*"+"0"*5)
print("*"*2+"*"+"0"*4)
print("*"*3+"*"+"0"*3)
print("*"*4+"*"+"0"*2)
print("*"*5+"*"+"0")

#NOMOR 15
print("\nPola 15:")
print("0"*6+"*")
print("0"*5+"*"+"*")
print("0"*4+"*"+"*"*2)
print("0"*3+"*"+"*"*3)
print("0"*2+"*"+"*"*4)
print("0"*1+"*"+"*"*5)

#NOMOR 16
print("\nPola 16:")
print("0"*6+"*")
print("0"*5+"*"+"*")
print("0"*4+"*"+"*"*2)
print("0"*3+"*"+"*"*3)
print("0"*2+"*"+"*"*4)
print("0"*1+"*"+"*"*5)

#NOMOR 17
print("\nPola 17:")
print("0"*6+"*")
print("0"*5+"*"+"0")
print("0"*4+"*"+"0"*2)
print("0"*3+"*"+"0"*3)
print("0"*2+"*"+"0"*4)
print("0"*1+"*"+"0"*5)

#NOMOR 18
print("\nPola 18:")
print("0"*1+"*"+"0"*5)
print("0"*2+"*"+"0"*4)
print("0"*3+"*"+"0"*3)
print("0"*4+"*"+"0"*2)
print("0"*5+"*"+"0")
print("0"*6+"0")

#NOMOR 19
print("\nPola 19:")
print("\nPola 19:")
rows = 6
cols = 7
for i in range(rows):
    if i == 0 or i == rows -1:
        print("0" * cols)
    else:
        print("0" + "*" * (cols - 2) + "0") 

#NOMOR 20
print("\nPola 20:")
for i in range(2):
    print("0"*7)
    print("*"*7)
    print("=======")