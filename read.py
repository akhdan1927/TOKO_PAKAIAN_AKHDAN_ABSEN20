from data import data_pakaian

def lihat_data():
    if len(data_pakaian) == 0:
        print("Belum ada data pakaian.")
    else:
        print("\n=== DATA PAKAIAN TOKO ===")
        for i, p in enumerate(data_pakaian, start=1):
            print(f"{i}. {p['jenis_pakaian']} - {p['nama_brand']} - {p['warna_pakaian']} - Ukuran: {p['ukuran']} - Rp{p['harga']} - Stok: {p['stok']} - Bahan: {p['bahan']}")