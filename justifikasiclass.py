class Hewan:
    def __init__(self, nama, usia, berat, pemilik):
        self.nama = nama
        self.usia = usia
        self.berat = berat
        self.pemilik = pemilik

    def tampil_info(self):
        print("Nama:", self.nama)
        print("Usia:", self.usia)
        print("Berat: {} kg".format(self.berat))
        print("Pemilik:", self.pemilik)

    def hitung_biaya(self):
        return 0


class HewanPerawatanRingan(Hewan):
    def __init__(self, nama, usia, berat, pemilik, jadwal_kontrol):
        super().__init__(nama, usia, berat, pemilik)
        self.jadwal_kontrol = jadwal_kontrol

    def hitung_biaya(self):
        return 150000


class HewanPerawatanIntensif(Hewan):
    def __init__(self, nama, usia, berat, pemilik, lama_rawat):
        super().__init__(nama, usia, berat, pemilik)
        self.lama_rawat = lama_rawat

    def hitung_biaya(self):
        return 500000 + (self.lama_rawat * 100000)


class KucingKampung(HewanPerawatanRingan):
    def __init__(self, nama, usia, berat, pemilik, jadwal_kontrol, jenis_makanan):
        super().__init__(nama, usia, berat, pemilik, jadwal_kontrol)
        self.jenis_makanan = jenis_makanan

    def tampil_info(self):
        super().tampil_info()
        print("Jenis Makanan:", self.jenis_makanan)


class Persia(HewanPerawatanIntensif):
    def __init__(self, nama, usia, berat, pemilik, lama_rawat, jenis_bulu):
        super().__init__(nama, usia, berat, pemilik, lama_rawat)
        self.jenis_bulu = jenis_bulu

    def tampil_info(self):
        super().tampil_info()
        print("Jenis Bulu:", self.jenis_bulu)

    def hitung_biaya(self):
        return super().hitung_biaya() + 200000


class AnjingRumahan(HewanPerawatanRingan):
    def __init__(self, nama, usia, berat, pemilik, jadwal_kontrol, kebiasaan_main):
        super().__init__(nama, usia, berat, pemilik, jadwal_kontrol)
        self.kebiasaan_main = kebiasaan_main

    def tampil_info(self):
        super().tampil_info()
        print("Kebiasaan Main:", self.kebiasaan_main)


class AnjingPenjaga(HewanPerawatanIntensif):
    def __init__(self, nama, usia, berat, pemilik, lama_rawat, tingkat_latihan):
        super().__init__(nama, usia, berat, pemilik, lama_rawat)
        self.tingkat_latihan = tingkat_latihan

    def tampil_info(self):
        super().tampil_info()
        print("Tingkat Latihan:", self.tingkat_latihan)

    def hitung_biaya(self):
        return super().hitung_biaya() + 300000


class TenagaMedis:
    def __init__(self, nama, id_pegawai):
        self.nama = nama
        self.id_pegawai = id_pegawai

    def tampil_info(self):
        print("Nama:", self.nama)
        print("ID Pegawai:", self.id_pegawai)

    def hitung_tarif(self):
        return 0


class PenangananHarian(TenagaMedis):
    def __init__(self, nama, id_pegawai, jam_kerja):
        super().__init__(nama, id_pegawai)
        self.jam_kerja = jam_kerja


class PenangananKhusus(TenagaMedis):
    def __init__(self, nama, id_pegawai, tingkat_keahlian):
        super().__init__(nama, id_pegawai)
        self.tingkat_keahlian = tingkat_keahlian


class DokterUmum(PenangananHarian):
    def __init__(self, nama, id_pegawai, jam_kerja, poli_umum):
        super().__init__(nama, id_pegawai, jam_kerja)
        self.poli_umum = poli_umum

    def hitung_tarif(self):
        return 100000


class DokterSpesialis(PenangananKhusus):
    def __init__(self, nama, id_pegawai, tingkat_keahlian, bidang_spesialis):
        super().__init__(nama, id_pegawai, tingkat_keahlian)
        self.bidang_spesialis = bidang_spesialis

    def hitung_tarif(self):
        return 300000


class PerawatGrooming(PenangananHarian):
    def __init__(self, nama, id_pegawai, jam_kerja, jenis_perawatan):
        super().__init__(nama, id_pegawai, jam_kerja)
        self.jenis_perawatan = jenis_perawatan

    def hitung_tarif(self):
        return 80000


class PerawatRawatInap(PenangananKhusus):
    def __init__(self, nama, id_pegawai, tingkat_keahlian, jumlah_pasien):
        super().__init__(nama, id_pegawai, tingkat_keahlian)
        self.jumlah_pasien = jumlah_pasien

    def hitung_tarif(self):
        return 150000