class Kamar:
    def __init__(self, nomor_kamar, tipe_kamar):
        self.nomor_kamar = nomor_kamar
        self.tipe_kamar = tipe_kamar
        self.__harga = self.set_harga()
        self.__fasilitas = self.set_fasilitas()
        self._tersedia = True

    def set_harga(self):
        if self.tipe_kamar == "BASIC":
            return 200000
        elif self.tipe_kamar == "LUXURY":
            return 400000
        elif self.tipe_kamar == "VIP":
            return 700000
        else:
            return 0

    def set_fasilitas(self):
        if self.tipe_kamar == "BASIC":
            return ["Breakfast", "Dinner"]
        elif self.tipe_kamar == "LUXURY":
            return ["Breakfast", "Lunch", "Dinner"]
        elif self.tipe_kamar == "VIP":
            return ["Breakfast", "Lunch", "Dinner", "Snack minibar"]
        else:
            return []

    @property
    def harga(self):
        return self.__harga

    def get_fasilitas(self):
        return self.__fasilitas


class Pemesanan:
    def __init__(self, nama_pemesan, kamar, lama_menginap, jumlah_orang,
                 spa=False, live_music=False, metode_pembayaran=None):
        self.nama_pemesan = nama_pemesan
        self.kamar = kamar
        self.__lama_menginap = lama_menginap
        self.jumlah_orang = jumlah_orang
        self.spa = spa
        self.live_music = live_music
        self.metode_pembayaran = metode_pembayaran

    def hitung_total_harga(self):
        harga_kamar = self.kamar.harga * self.__lama_menginap 
        total = harga_kamar + (50000 if self.spa else 0) + (75000 if self.live_music else 0)
        diskon = 0
        persen_diskon = 0
        if total > 1000000:
            diskon += total * 0.1
            persen_diskon = 10

        if self.spa or self.live_music:
            diskon += total * 0.05
            persen_diskon += 5
        total_akhir = total - diskon
        return total, diskon, total_akhir, persen_diskon

    def proses_pembayaran(self):
        print("=== HALAMAN PEMBAYARAN ===")
        print("Metode:", self.metode_pembayaran)

        if self.metode_pembayaran == "Cash":
            input("Silakan bayar di kasir... tekan ENTER jika sudah bayar ")

        elif self.metode_pembayaran == "QRIS":
         total, diskon, total_akhir , persen_diskon = self.hitung_total_harga()
         print(total, diskon, persen_diskon)
         print("Tampilkan QRIS dengan data:")
         input("Silakan scan QRIS... tekan ENTER jika sudah bayar ")
         
        elif self.metode_pembayaran in ["Kartu Debit", "E-Wallet"]:
            input(f"Silakan bayar menggunakan {self.metode_pembayaran}... tekan ENTER jika sudah bayar ")
        else:   
                print("Metode pembayaran tidak valid! Proses pembayaran dibatalkan.")
                return

    def tampilkan_struk(self):
        total, diskon, total_akhir , persen_diskon = self.hitung_total_harga()

        print("*** STRUK PEMESANAN ***")
        print("Nama:", self.nama_pemesan)
        print("Nomor Kamar:", self.kamar.nomor_kamar)
        print("Harga Kamar:", self.kamar.harga)
        print("Tipe Kamar:", self.kamar.tipe_kamar)
        print("Lama Menginap:", self.__lama_menginap, "malam")
        print("Jumlah Orang:", self.jumlah_orang)

        print("Fasilitas Kamar:")
        for f in self.kamar.get_fasilitas():
            print("-",f)

        print("Tambahan:")
        print("SPA:", "Ya" if self.spa else "Tidak")
        print("Live Music:", "Ya" if self.live_music else "Tidak")

        print("Metode Pembayaran:", self.metode_pembayaran)
        print("Harga Kamar:", self.kamar.harga)
        print("tambahan SPA:", 50000 if self.spa else 0)
        print("tambahan Live Music:", 75000 if self.live_music else 0)
        print("Subtotal:", total)
        print("Diskon:", f"{persen_diskon}% (Rp{diskon})")
        print("Total Bayar:", total_akhir)

daftar_kamar = [
    Kamar(101, "BASIC"),
    Kamar(102, "BASIC"),
    Kamar(201, "LUXURY"),
    Kamar(202, "LUXURY"),
    Kamar(301, "VIP"),
]


def tampilkan_kamar_tersedia():
    print("*** KAMAR TERSEDIA ***")
    for kamar in daftar_kamar:
        if kamar._tersedia:
            print(f"Nomor: {kamar.nomor_kamar}")
            print(f"Tipe: {kamar.tipe_kamar}")
            print(f"Harga: {kamar.harga}")
            print("Fasilitas:", ", ".join(kamar.get_fasilitas()))


def cari_kamar(nomor):
    for kamar in daftar_kamar:
        if kamar.nomor_kamar == nomor:
            return kamar
    return None


