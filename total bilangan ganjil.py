n_awal = int(input("Masukkan nilai awal:"))
n_akhir = int(input("Masukkan nilai akhir:"))
total_ganjil = sum(i for i in range(n_awal, n_akhir+1)if i % 2 != 0)
print("Total bilangan ganjil:", total_ganjil)