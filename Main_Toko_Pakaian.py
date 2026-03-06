# ---------- LOGIN ---------
import create
import read
import updatedalete

username_benar = "boss akhdan"
password_benar = "ceo pakaian"

def login():
    print("=== LOGIN TOKO PAKAIAN ===")

    while True:
        user = input("Username: ")
        pw = input("Password: ")

        if user == username_benar and pw == password_benar:
            print("Login berhasil!\n")
            break
        else:
            print("Username atau password salah!\n")

# ---------- MENU ----------
def menu():
    while True:
        print("\n===== MENU TOKO PAKAIAN =====")
        print("1. Tambah Data Pakaian")
        print("2. Lihat Data Pakaian")
        print("3. Edit Data Pakaian")
        print("4. Hapus Data Pakaian")
        print("5. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
           create.tambah_data()

        elif pilih == "2":
            read.lihat_data()

        elif pilih == "3":
            updatedalete.edit_data()

        elif pilih == "4":
            updatedalete.hapus_data()

        elif pilih == "5":
            print("Program selesai.")
            break

        else:
            print("Menu tidak tersedia!")

# ---------- PROGRAM UTAMA ----------
login()
menu()