from justifikasiclass import *

# Membuat objek hewan
kucing1 = Persia(
    "Pusshy",
    2,
    4.5,
    "Vanesa",
    3,
    "Panjang"
)

anjing1 = AnjingPenjaga(
    "Rocky",
    5,
    12,
    "Andi",
    5,
    "Tinggi"
)

# Menampilkan info hewan
print("=== DATA HEWAN ===")
kucing1.tampil_info()
print("Biaya Perawatan: Rp {}".format(kucing1.hitung_biaya()))

print()

anjing1.tampil_info()
print("Biaya Perawatan: Rp {}".format(anjing1.hitung_biaya()))

print("\n====================\n")

# Membuat objek tenaga medis
dokter1 = DokterSpesialis(
    "Dr. Sinta",
    "D001",
    "Senior",
    "Bedah Hewan"
)

perawat1 = PerawatGrooming(
    "Rina",
    "P010",
    "08.00 - 16.00",
    "Grooming Premium"
)

# Menampilkan info tenaga medis
print("=== DATA TENAGA MEDIS ===")
dokter1.tampil_info()
print("Tarif Dokter: Rp {}".format(dokter1.hitung_tarif()))

print()

perawat1.tampil_info()
print("Tarif Grooming: Rp {}".format(perawat1.hitung_tarif()))