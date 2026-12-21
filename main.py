# CLASS MAHASISWA
class Mahasiswa:

    def __init__(self, nim, nama, jurusan):
        self.__nim = nim
        self.__nama = nama
        self.__jurusan = jurusan

    # METHOD MENAMPILKAN DATA
    def tampilkan_info(self):
        print("NIM     :", self.__nim)
        print("Nama    :", self.__nama)
        print("Jurusan :", self.__jurusan)

        # CLASS TURUNAN
class MahasiswaAktif(Mahasiswa):

    def __init__(self, nim, nama, jurusan, semester):
        super().__init__(nim, nama, jurusan)
        self.semester = semester

    # METHOD OVERRIDE
    def tampilkan_info(self):
        super().tampilkan_info()
        print("Semester:", self.semester)
        print("Status  : Mahasiswa Aktif")

        # CLASS SISTEM MANAJEMEN
class SistemMahasiswa:

    def __init__(self):
        self.data_mahasiswa = []

    # METHOD TAMBAH DATA
    def tambah_mahasiswa(self):
        print("\n=== TAMBAH MAHASISWA ===")

        nim = input("Masukkan NIM: ")
        nama = input("Masukkan Nama: ")
        jurusan = input("Masukkan Jurusan: ")
        semester = input("Masukkan Semester: ")

        mahasiswa = MahasiswaAktif(
            nim, nama, jurusan, semester
        )

        self.data_mahasiswa.append(mahasiswa)

        print("Data mahasiswa berhasil ditambahkan!")

    # METHOD TAMPIL DATA
    def tampilkan_semua(self):
        print("\n=== DATA MAHASISWA ===")

        if len(self.data_mahasiswa) == 0:
            print("Belum ada data mahasiswa.")
        else:
            for mahasiswa in self.data_mahasiswa:
                print("----------------------")
                mahasiswa.tampilkan_info()

    # METHOD CARI DATA
    def cari_mahasiswa(self):
        nim = input("Masukkan NIM yang dicari: ")

        for mahasiswa in self.data_mahasiswa:
            if mahasiswa._Mahasiswa__nim == nim:
                print("\nData ditemukan!")
                mahasiswa.tampilkan_info()
                return

        print("Mahasiswa tidak ditemukan.")

        # PROGRAM UTAMA
sistem = SistemMahasiswa()

while True:

    print("\n==============================")
    print(" SISTEM MANAJEMEN MAHASISWA")
    print("==============================")
    print("1. Tambah Mahasiswa")
    print("2. Tampilkan Mahasiswa")
    print("3. Cari Mahasiswa")
    print("4. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        sistem.tambah_mahasiswa()

    elif pilihan == "2":
        sistem.tampilkan_semua()

    elif pilihan == "3":
        sistem.cari_mahasiswa()

    elif pilihan == "4":
        print("Program selesai. Terima kasih!")
        break

    else:
        print("Pilihan tidak valid!")