from data import data_pakaian
from read import lihat_data

def edit_data():
    lihat_data()

    if len(data_pakaian) > 0:
        nomor = int(input("Pilih nomor pakaian: ")) - 1

        if nomor < len(data_pakaian):
            jenis_pakaian = input("Jenis pakaian baru: ")
            nama_brand = input("Nama brand baru: ")
            warna_pakaian = input("Warna pakaian baru: ")
            ukuran = input("Ukuran baru: ")
            harga = input("Harga baru: ")
            stok = input("Stok baru: ")
            bahan = input("Bahan pakaian baru: ")

            data_pakaian[nomor]["jenis_pakaian"] = jenis_pakaian
            data_pakaian[nomor]["nama_brand"] = nama_brand
            data_pakaian[nomor]["warna_pakaian"] = warna_pakaian
            data_pakaian[nomor]["ukuran"] = ukuran
            data_pakaian[nomor]["harga"] = harga
            data_pakaian[nomor]["stok"] = stok
            data_pakaian[nomor]["bahan"] = bahan

            print("Data pakaian berhasil diupdate!")


def hapus_data():
    lihat_data()

    if len(data_pakaian) > 0:
        nomor = int(input("Pilih nomor pakaian yang dihapus: ")) - 1

        if nomor < len(data_pakaian):
            data_pakaian.pop(nomor)
            print("Data pakaian berhasil dihapus!")