n_awal = int(input("Masukkan bilangan awal: "))
n_akhir = int(input("Masukkan bilangan akhir: "))

jumlah_prima = 0
daftar_prima = []

for angka in range(n_awal, n_akhir + 1):
    if angka > 1:
        for i in range(2, int(angka ** 0.5) + 1):
            if angka % i == 0:
                break
        else:

            daftar_prima.append(angka) 
            jumlah_prima += 1

print(f"\nBilangan prima dari {n_awal} hingga {n_akhir}:{daftar_prima}")
print(f"Jumlah total bilangan prima: {jumlah_prima}")