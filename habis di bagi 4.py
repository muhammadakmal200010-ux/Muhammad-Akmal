print("\nHabis dibagi 4:")
n_awal = int(input("Masukkan nilai awal:"))
n_akhir = int(input("Masukkan nilai akhir:"))
for i in range(n_awal, n_akhir +1):
    if i % 4 == 0:
        print(i,end='')
        print()