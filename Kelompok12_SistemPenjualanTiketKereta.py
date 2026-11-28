from datetime import datetime

daftarStruk = []
daftarData = []

admin = {}
user = {}
history = {}
jalur = {
    1: ('Surabaya - Pasuruan', 20000),
    2: ('Surabaya - Sidoarjo', 15000),
    3: ('Surabaya - Mojokerto', 15000),
    4: ('Surabaya - Bojonegoro', 18000),
    5: ('Surabaya - Malang', 25000),
}
gerbong = {
    1: ('Ekonomi', 'Snack(BAWA SENDIRI) + Minum(AIR AC) + LESEHAN', 0),
    2: ('Bisnis', 'AC + Snack + Minum + Prioritas Boarding (Rp450000)', 450000),
    3: ('Eksekutif', 'AC + Snack + Minum + Prioritas Boarding + Free Makan 1x (Rp800000)', 800000),
}

def inputTanggal():
    while True:
        tanggal = input("Masukkan Tanggal Pemberangkatan Anda : ")
        try:
            datetime.strptime(tanggal, "%d - %m - %Y")
            return tanggal
        except ValueError:
            print("FORMAT ANDA SALAH (Contoh : dd - mm - yyyy)")

def inputTanggal1():
    while True:
        tanggal = input("Masukkan Tanggal Pulang Anda : ")
        try:
            datetime.strptime(tanggal, "%d - %m - %Y")
            return tanggal
        except ValueError:
            print("FORMAT ANDA SALAH (Contoh : dd - mm - yyyy)")

def keTanggal(teks):
    return datetime.strptime(teks, "%d - %m - %Y")

def inputPergi(tanggalBayar):
    while True:
        pergi = inputTanggal()
        if keTanggal(pergi) >= keTanggal(tanggalBayar):
            return pergi
        print("TOLONG MASUKKAN TANGGAL, SEBELUM HARI INI")

def inputPulang(pergi):
    while True:
        pulang = inputTanggal1()
        if keTanggal(pulang) >= keTanggal(pergi):
            return pulang
        print("TOLONG MASUKKAN TANGGAL, SETELAH HARI INI")

def pembayaran(total):
    while True:
        try:
            bayar = int(input(f"Masukkan Pembayaran (total : Rp{total}) : "))
            if bayar < total :
                print(f"Pembayaran Gagal, Uang anda kurang dari Rp{total}")
                continue
            return bayar
        except ValueError:
            print("Harus berupa angka")

def frame(teks):
    frame1 = "=" * (len(teks) + 4)
    print(f"{frame1}")
    print(f"= {teks} =")
    print(f"{frame1}")

def FrameStruk(teks):
    print("=" * 45)
    print(teks.center(45))
    print("=" * 45)

def buatStruk(data):
    baris = [
        "=" * 45,
        "JADWAL TIKET ANDA".center(45),
        "=" * 45,
        f"{'Nama Penumpang':<20} : {data['Nama Penumpang']}",
        f"{'Jalur':<20} : {data['Jalur']}",
        f"{'Kelas Kereta':<20} : {data['Kelas Kereta']}",
        f"{'Jadwal Pemberangkatan':<20} : {data['Tanggal Pemberangkatan']}",
    ]
    if data["Tanggal Pulang"] != "-":
        baris.append(f"{'Tanggal Pulang':<20} : {data['Tanggal Pulang']}")
    baris.append("=" * 45)
    return "\n".join(baris)

def ambilpilihan():
    while True:
        frame("SELAMAT DATANG DI STASIUN SURABAYA")
        print()
        frame("HALAMAN LOGIN")
        print("1. Admin")
        print("2. User")
        print("3. Keluar")
        print ()

        try:
            pilihan = int(input("Masukkan Pilihan Dari 1 - 3 = "))
            if 1 <= pilihan <= 3:
                return pilihan
            print("Hanya Boleh Memasukkan Angka dari 1 - 3")
        except ValueError:
            print("Itu Bukan Sebuah Angka!")

nameAdmin = "admin" 
password = "admin123"

while True:
    pilihan = ambilpilihan()

    if pilihan == 1:
        print()
        while True:
            frame("HALAMAN LOGIN ADMIN")

            try:
                admin = input("Masukkan Nama Admin: ").strip().lower()
                if not admin.isalpha():
                    print("Maaf Hanya Boleh Masukkan Nama Dalam Bentuk Huruf")
                    continue
                elif admin != nameAdmin:
                    print("Maaf Username Admin Salah")
                    continue
            except ValueError:
                print("Maaf Hanya Boleh Masukkan Nama Dalam Bentuk Huruf")
                continue
            break

        while True:
            adminPassword = input("Passwoard : ")
            if len(adminPassword) < 8:
                print("PASSWOARD MINIMAL 8 KARAKTER")
                continue
            if adminPassword != password:
                print("MAAF PASSWORD ADMIN SALAH")
                continue
            break

        print()
        while True:
            frame("MENU ADMIN")
            print("1 -> Tambahkan Jalur Kereta")
            print("2 -> Menghapus Data")
            print("3 -> Tampilkan Semua Data Jalur")
            print("4 -> Tampilkan Semua Data User")
            print("Ketik '5' Untuk Kembali Ke Halaman Login")

            print()
            while True:
                try:
                    pilihan = int(input("\nMasukkan Pilihan Dari 1 - 5 = "))
                    if 1 <= pilihan <= 5:
                        break
                    print("Hanya Boleh Memasukkan Angka dari 1 - 5")
                except ValueError:
                    print("Itu Bukan Sebuah Angka!")

            if pilihan == 1:
                nama = input("Nama jalur baru: ")
                harga = int(input("Harga: "))
                jalur[max(jalur) + 1] = (nama, harga)
                print("JALUR BERHASIL DITAMBAHKAN")
                print()
                continue

            elif pilihan == 2:
                for nomor, (rute, harga) in jalur.items():
                    print(f"{nomor} -> {rute} -> Rp{harga}")
                nomor = int(input("Mana Jalur Yang Mau Anda Hapus : "))
                if nomor in jalur:
                    jalur.pop(nomor)
                    print(f"Jalur {rute} Berhasil Dihapus")
                else:
                    print("Maaf Rute Tidak Ditemukan")
                print("ANDA AKAN KEMBALI KE MENU ADMIN")
                print()
                continue

            elif pilihan == 3:
                print()
                frame("JALUR KERETA YANG TERSEDIA")
                for nomor, (rute, harga) in jalur.items():
                    print(f"{nomor} -> {rute} -> Rp{harga}")
                print()
                continue

            elif pilihan == 4:
                if not user:
                    print("BELUM ADA USER YANG TERDAFTAR")
                for username, passwordUser in user.items():
                    print(f"Nama User {username} Dengan Password {passwordUser}")
                print()
                continue

            elif pilihan == 5:
                print()
            break

    if pilihan == 2:
        while True:
            print()
            frame("HALAMAN LOGIN USER")            
            try:
                username = input("Masukkan Username Anda : ")
                if not username.isalpha():
                    print("Maaf Hanya Boleh Memasukkan Huruf")
                    continue
            except ValueError:
                print("Maaf Hanya Boleh Memasukkan Huruf Saja")
                continue
            break

        while True:
            passwordUser = input("Passwoard : ")
            if len(passwordUser) < 8:
                print("PASSWOARD MINIMAL 8 KARAKTER")
                continue

            if username in user:
                print(f"Akun {username} Sudah Ada")
            else:
                user[username] = passwordUser
                print(f"Akun {username} Dengan Password {passwordUser} Berhasil Dibuat")
            break

        while True:
            print()
            frame("MENU USER")
            print("\n==== JALUR YANG TERSEDIA ====")
            for rute, harga in jalur.values():
                print(f"{rute} -> Dengan Harga : Rp{harga}")
            print()   
            print("1 -> Beli Tiket Kereta")
            print("2 -> Tampilkan History Pembelian")
            print("3 -> Reschedule Tiket Kereta")
            print("Ketik '4' Untuk Selesai")

            while True:
                try:
                    pilihan = int(input("\nMasukkan Pilihan Dari 1 - 4 = "))
                    if 1 <= pilihan <= 4:
                        break
                    print("Hanya Boleh Memasukkan Angka dari 1 - 4")
                except ValueError:
                    print("Itu Bukan Sebuah Angka!")

            if pilihan == 1:
                print()
                for nomor, (rute, harga) in jalur.items():
                    print(f"{nomor} -> {rute} -> Rp{harga}")
                while True:
                    try:
                        pilihan = int(input("\nMasukkan Nomor Jalur yang ingin anda pilih : "))
                        if pilihan in jalur:
                            break
                        print("Masukkan nomor jalur yang tersedia : ")
                    except ValueError:
                        print("Itu Bukan Sebuah Angka!")

                if pilihan != 0:
                    print()
                    rute, harga = jalur[pilihan]
                    for nomor, (nama, benefit, hargaGerbong) in gerbong.items():
                        print(f"{nomor} -> {nama} -> {benefit}")
                    while True:
                        print()
                        try:
                            kelasGerbong = int(input("Masukkan Gerbong Pilihan Anda : "))
                            if kelasGerbong in gerbong:
                                break
                            print("Maaf Gerbong Tidak Ditemukan")
                        except ValueError:
                            print("Itu Bukan Sebuah Angka")
                    nama, benefit, hargaGerbong = gerbong[kelasGerbong]

                    while True:
                        print()
                        try:
                            tipe = input(("Pulang - Pergi = PP / Pergi Saja = PS) : ")).strip().upper()
                            if tipe not in ("PP", "PS"):
                                print("Maaf Tidak Valid")
                                continue
                            break
                        except ValueError:
                            print("Maaf Input Tidak Valid")
                            continue

                    while True:
                        print()
                        frame("Pembelian diatas tiga mendapatkan diskon sebesar 10% : ")
                        try:
                            jumlah = int(input("Masukkan Jumlah Tiket Yang Akan Anda Beli : "))
                            if jumlah <= 0:
                                print("Jumlah Yang Anda Inputkan Salah")
                                continue
                        except ValueError:
                            print("Itu Bukan Sebuah Angka")
                            continue
                        break

                    total = harga + hargaGerbong
                    tanggalBayar = datetime.now().strftime("%d - %m - %Y")
                    waktuBayar = datetime.now().strftime("%H:%M:%S")
                    if tipe.lower() == "pp":
                        seluruh = total * jumlah * 2
                        pergi = inputPergi(tanggalBayar)
                        pulang = inputPulang(pergi)
                    else:
                        seluruh = total * jumlah
                        pergi = inputPergi(tanggalBayar)
                    if jumlah > 3:
                        diskon = int(seluruh * 0.10)
                        akhir = seluruh - diskon
                        hargaAkhir = (f"Rp{akhir}")
                    else:
                        akhir = seluruh
                        hargaAkhir = (f"Rp{akhir}")
                    
                    print()
                    frame("Total Yang Harus Anda Bayar")
                    print(f"\nNama Penumpang : {username}")
                    print(f"Jalur Yang Anda Tempuh : {rute}")
                    print(f"Kelas Kereta : {nama}")
                    print(f"Tanggal Pemberangkatan : {pergi}")
                    if tipe.lower() == "pp":
                        print(f"Tanggal Pulang : {pulang}")
                    print(f"Jumlah Tiket : {jumlah} Tiket")
                    print(f"Total Harga Awal : {seluruh}")
                    print(f"Total Harga Akhir: {akhir}")
                    print("\n===========================\n")
                    TanggalBayar = datetime.now().strftime("%d - %m - %Y")
                    if jumlah > 3:
                        frame("SELAMAT ANDA MENDAPATKAN DISKON 10%")
                    else:
                        frame("MAAF ANDA TIDAK MENDAPATKAN DISKON")
                    bayar = pembayaran(akhir)
                    kembalian = bayar - akhir
                    print()
                    print()

                def struk():
                    baris = [
                    "=" * 45,
                    "STRUK PEMBELIAN TIKET KERETA API".center(45),
                    "=" * 45,
                    "",
                    f"\n{'Nama Penumpang':<20} : {username}"
                    f"\n{'Jalur':<20} : {rute}"
                    f"\n{'Kelas Kereta':<20} : {nama}"
                    f"\n{'Tanggal Pemberangkatan':<20} : {pergi}"
                    ]
                    if tipe.lower() == "pp":
                        baris.append(f"{'Tanggal Pulang':<20} : {pulang}")
                    
                    baris += [
                    f"{'Jumlah Tiket':<20} : {jumlah} Tiket",
                    "-" * 45,
                    "DETAIL PEMBAYARAN".center(45),
                    "-" * 45,
                    f"{'Total Bayar Anda':<20} : {hargaAkhir}",
                    f"{'Total Harga':<20} : Rp{seluruh}",
                    f"{'Total Bayar':<20} : Rp{akhir}",
                    f"{'Uang Dibayar':<20} : Rp{bayar}",
                    f"{'Kembalian':<20} : Rp{kembalian}",
                    f"\n{'Tanggal Pembayaran':<20} : {tanggalBayar}",
                    f"{'Waktu Pembayaran':<20} : {waktuBayar}",
                    "=" * 45,
                    "PEMBAYARAN BERHASIL".center(45),
                    "TERIMA KASIH".center(45),
                    "=" * 45,
                    "",
                    "",
                    ]
                    return "\n".join(baris)
            
                isiStruk = struk()
                print(f"\n {isiStruk} \n")
                daftarStruk.append(isiStruk)
                dataStruk = {
                    "Nama Penumpang" : username,
                    "Jalur" : rute,
                    "Kelas Kereta" : nama,
                    "Tanggal Pemberangkatan" : pergi,
                    "Tanggal Pulang" : pulang if tipe.lower() == "pp" else "-",
                }
                daftarData.append(dataStruk)
                pilihan = 0

            if pilihan == 2:
                print()
                frame("HISTORY PEMBELIAN")
                if not daftarStruk:
                    print("BELUM ADA RIWAYAT PEMBELIAN")
                for nomor, isi in enumerate(daftarStruk, 1):
                    print(f"\n=== PEMBELIAN KE-{nomor} ===")
                    print(isi)
                    print()

            if pilihan == 3:
                print()
                if not daftarData:
                    print("BELUM ADA TIKET YANG BISA DIUBAH")
                    continue

                nomor = 1
                for daftar in daftarData:
                    print(f"{nomor}, {daftar['Jalur']} -> {daftar['Tanggal Pemberangkatan']}")
                    nomor += 1

                while True:
                    try:
                        pilihan = int(input("\nPilih Tiket Yang Akan Anda Ubah(harus berupa nomer urut) : "))
                        if 1 <= pilihan <= len(daftarStruk):
                            break
                        print("PEMILIHAN TIKET TIDAK VALID")
                    except ValueError:
                        print("PEMILIHAN HANYA MELAYANI ANGKA")

                data = daftarData[pilihan - 1]

                print()
                frame("MENU RESCHEDULE")
                print("1. Perubahan Jadwal")
                print("2. Batalkan Pesanan Tiket")
                print()

                while True:
                    try:
                        pilihanReschedule = int(input("Masukkan Pilihan 1 - 2 : "))
                        if 1 <= pilihan <= 2:
                            break
                        print("MOHON HANYA INPUTKAN ANGKA 1 - 2")
                    except ValueError:
                        print("ITU BUKAN SEBUAH ANGKA")

                if pilihanReschedule == 1:
                    hariIni = datetime.now().strftime("%d - %m - %Y")

                    berangkatLama = data["Tanggal Pemberangkatan"]
                    pulangLama = data["Tanggal Pulang"]

                    data["Tanggal Pemberangkatan"] = inputPergi(hariIni)

                    if data["Tanggal Pulang"] != "-":
                        data["Tanggal Pulang"] = inputPulang(data["Tanggal Pemberangkatan"])

                    isi = daftarStruk[pilihan - 1]
                    isi = isi.replace(berangkatLama, data["Tanggal Pemberangkatan"])

                    if pulangLama != "-":
                        isi = isi.replace(pulangLama, data["Tanggal Pulang"])

                    daftarStruk[pilihan - 1] = isi

                    print("\nJADWAL BERHASIL DIUBAH")
                    print(buatStruk(data))

                else:
                    ruteDibatalkan = data["Jalur"]
                    daftarData.remove(data)
                    daftarStruk.pop(pilihan - 1)
                    print(f"\nPESANAN TIKET {ruteDibatalkan} BERHASIL DIBATALKAN")

            if pilihan == 4:
                print()
                break

    if pilihan == 3:
        print()
        frame("ANDA BERHASIL KELUAR.")
        print()
        break
    else:
        print("PILIHAN TIDAK VALID, SILAHKAN PILIH 1-3")