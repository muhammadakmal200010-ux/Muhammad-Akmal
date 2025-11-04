import math
n = int(input("\nMasukkan n untuk faktorial: "))
hasil = math.factorial(n)
print(f"{n}! =","x".join(str(i) for i in range(n,0,-1)), "=",hasil)