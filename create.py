from data import data_pakaian

def tambah_data():
    jenis_pakaian = input("Jenis pakaian: ")
    nama_brand = input("Nama brand: ")
    warna_pakaian = input("Warna pakaian: ")
    ukuran = input("Ukuran pakaian: ")
    harga = input("Harga pakaian: ")
    stok = input("Stok pakaian: ")
    bahan = input("Bahan pakaian: ")

    pakaian = {
        "jenis_pakaian": jenis_pakaian,
        "nama_brand": nama_brand,
        "warna_pakaian": warna_pakaian,
        "ukuran": ukuran,
        "harga": harga,
        "stok": stok,
        "bahan": bahan
    }

    data_pakaian.append(pakaian)
    print("Data pakaian berhasil ditambahkan!")