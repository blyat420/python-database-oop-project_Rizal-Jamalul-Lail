import math

#  CLASS INDUK (ABSTRAK)

class BangunDatar:
    def luas(self):
        pass

    def keliling(self):
        pass

#  CLASS PERSEGI

class Persegi(BangunDatar):
    def __init__(self, sisi):
        self.sisi = sisi
    def luas(self):
        return self.sisi * self.sisi

    def keliling(self):
        return 4 * self.sisi

#  CLASS PERSEGI PANJANG

class PersegiPanjang(BangunDatar):
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    def luas(self):
        return self.panjang * self.lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)

 #  CLASS LINGKARAN   

class Lingkaran(BangunDatar):
    def __init__(self, jari2):
        self.jari2 = jari2

    def luas(self):
        return math.pi * self.jari2 ** 2

    def keliling(self):
        return 2 * math.pi * self.jari2
    
#  ARRAY (LIST) PENYIMPAN OBJEK

bangun_list = []

#  INPUT USER (LOOP)

while True:
    print("\nPilih bangun datar:")
    print("1. Persegi")
    print("2. Persegi Panjang")
    print("3. Lingkaran")
    print("0. Selesai")

    pilihan = input("Masukkan pilihan: ")


#  KELUAR DARI PROGRAM
    if pilihan == "0":
        break

    #  PILIHAN PERSEGI
    elif pilihan == "1":
        sisi = float(input("Masukkan sisi: "))
        bangun = Persegi(sisi)

    #  PILIHAN PERSEGI PANJANG
    elif pilihan == "2":
        panjang = float(input("Masukkan panjang: "))
        lebar = float(input("Masukkan lebar: "))
        bangun = PersegiPanjang(panjang, lebar)

   #  PILIHAN LINGKARAN
    elif pilihan == "3":
        jari2 = float(input("Masukkan jari-jari: "))
        bangun = Lingkaran(jari2)

    #  INPUT TIDAK VALID
    else:
        print(" Pilihan tidak valid!")
        continue

 #  TAMBAHKAN KE ARRAY
    bangun_list.append(bangun)

#  OUTPUT HASIL PERHITUNGAN

print("\nHasil Perhitungan:")

for i, b in enumerate(bangun_list, start=1):
    print(f"\nBangun ke-{i}")
    print("Luas:", b.luas())
    print("Keliling:", b.keliling())

#  SIMPAN HASIL KE FILE
  
with open("hasil.txt", "w") as file:
    for i, b in enumerate(bangun_list, start=1):
        file.write(f"Bangun ke-{i}\n")
        file.write(f"Luas: {b.luas()}\n")
        file.write(f"Keliling: {b.keliling()}\n")
        file.write("-------------------\n")

#  BACA DAN TAMPILKAN FILE

print("\n Hasil berhasil disimpan ke file 'hasil.txt'")


print("\nIsi file hasil.txt:\n")

with open("hasil.txt", "r") as file:
    print(file.read())
    
    