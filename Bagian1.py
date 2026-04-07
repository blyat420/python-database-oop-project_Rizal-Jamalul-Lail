import mysql.connector

#  KONEKSI KE DATABASE

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="database_angka"
)

cursor = db.cursor()

#  AMBIL DATA DARI DATABASE

cursor.execute("SELECT id, angka FROM angka")
data = cursor.fetchall()

#  MAPPING TEKS MENJADI ANGKA

mapping = {
    "satu": 1, "dua": 2, "tiga": 3, "empat": 4,
    "lima": 5, "enam": 6, "tujuh": 7,
    "delapan": 8, "sembilan": 9, "sepuluh": 10
}

#  UPDATE DATA KE DATABASE

for row in data:
    id = row[0]
    teks = row[1]

    if teks in mapping:
        angka_baru = mapping[teks]

        cursor.execute(
            "UPDATE angka SET angka = %s WHERE id = %s",
            (str(angka_baru), id)
        )

db.commit()

#  SORTING + CEK GANJIL / GENAP

cursor.execute("SELECT * FROM angka ORDER BY angka ASC")
data = cursor.fetchall()

print("+----+----------+---------+")
print("| id | angka    | jenis   |")
print("+----+----------+---------+")

for row in data:
    id = row[0]
    angka = int(row[1])  # penting!

    if angka % 2 == 0:
        jenis = "Genap"
    else:
        jenis = "Ganjil"

    print(f"| {id:<2} | {angka:<8} | {jenis:<7} |")

print("+----+----------+---------+")

#  INPUT USER UNTUK DELETE DATA

pilihan = input("\nHapus data (ganjil/genap)? ").lower()

#  PROSES DELETE DATA

if pilihan == "ganjil":
    cursor.execute("DELETE FROM angka WHERE angka % 2 != 0")
    print("Data ganjil berhasil dihapus!")
elif pilihan == "genap":
    cursor.execute("DELETE FROM angka WHERE angka % 2 = 0")
    print("Data genap berhasil dihapus!")
else:
    print("Pilihan tidak valid!")

db.commit()

#  TAMPILKAN HASIL AKHIR


cursor.execute("SELECT * FROM angka ORDER BY angka ASC")
data = cursor.fetchall()

print("\n+----+----------+")
print("| id | angka    |")
print("+----+----------+")

for row in data:
    print(f"| {row[0]:<2} | {row[1]:<8} |")

print("+----+----------+")