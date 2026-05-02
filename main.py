from pemesaananhotel.pemesanankamarhotel import Kamar, Pemesanan 
daftar_kamar = [
    Kamar(101, "BASIC" ),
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


def main():
    print("*** SISTEM PEMESANAN HOTEL ***")

    tampilkan_kamar_tersedia()

    try:
        nomor = int(input("\nPilih nomor kamar: "))
    except ValueError:
        print("Input harus angka!")
        return

    kamar_pilih = cari_kamar(nomor)
    if kamar_pilih and kamar_pilih._tersedia:
        nama = input("Masukkan nama pemesan: ")
        lama = int(input("Masukkan lama menginap (malam): "))
        jumlah_orang = int(input("Jumlah orang menginap: "))
        
        spa = input("Tambah SPA? (y/n): ").lower() == "y"
        music = input("Tambah Live Music? (y/n): ").lower() == "y"

        print("\nPilih metode pembayaran:")
        print("1. Cash")
        print("2. Kartu Debit")
        print("3. QRIS")
        print("4. E-Wallet")

        pilih = input("Masukkan pilihan (1/2/3/4): ")

        if pilih == "1":
            metode = "Cash"
        elif pilih == "2":
            metode = "Kartu Debit"
        elif pilih == "3":
            metode = "QRIS"
        elif pilih == "4":
            metode = "E-Wallet"
        else:
            metode = "Tidak diketahui"

        kamar_pilih._tersedia = False

        p = Pemesanan(nama, kamar_pilih, lama, jumlah_orang, spa, music, metode)

        p.proses_pembayaran()
        p.tampilkan_struk()

    else:
        print("Kamar tidak tersedia atau tidak ditemukan!")


if __name__ == "__main__":
    main()