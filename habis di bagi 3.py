n_awal = int(input("\nMasukkan n_awal:"))
n_akhir = int(input("\nMasukkan n_akhir:"))
print("Habis dibagi 3:")
for i in range(n_awal, n_akhir+1):
    if i % 3 == 0:
        print(i,end='')
        print()