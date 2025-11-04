n_awal = int(input("Masukkan bilangan awal: "))
n_akhir = int(input("Masukkan bilangan akhir: "))

print(f"\nBilangan prima dari {n_awal} hingga {n_akhir} adalah:")

for angka in range(n_awal, n_akhir + 1):
    if angka > 1:
        for i in range(2, int (angka ** 0.5) + 1):
            if angka % i == 0:
                break
            else:
                print(angka, end=" ")