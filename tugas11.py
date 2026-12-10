import datetime
import os
import string
import random

buku_template = {
    'judul': 'judul',
    'penulis': 'penulis',
    'tahun_terbit': 0000,
    'terakhir_pinjam': datetime.datetime(1111, 1, 11),
    'status': 'TERSEDIA'
}

data_perpustakaan = {}

while True:
    os.system("cls") 
    print(f"{'SELAMAT DATANG':^35}")
    print(f"{'SISTEM MANAJEMEN PERPUSTAKAAN':^35}")
    print("-" * 35)

    buku = dict.fromkeys(buku_template.keys())
    
    # Input data buku
    buku['judul'] = input("Judul Buku\t\t: ")
    buku['penulis'] = input("Penulis\t\t\t: ")
    buku['tahun_terbit'] = int(input("Tahun Terbit (YYYY)\t: "))
    
    print("\n--- Tanggal Terakhir Pinjam ---")
    TAHUN_PINJAM = int(input("Tahun Pinjam (YYYY)\t: "))
    BULAN_PINJAM = int(input("Bulan Pinjam (1-12)\t: "))
    TANGGAL_PINJAM = int(input("Tanggal Pinjam (1-31)\t: "))
    buku['terakhir_pinjam'] = datetime.datetime(TAHUN_PINJAM, BULAN_PINJAM, TANGGAL_PINJAM)
    
    buku['status'] = input("\nStatus (TERSEDIA/TIDAK)\t: ").upper()

    
    KEY = ''.join((random.choice(string.ascii_uppercase) for i in range(6)))
    MULTI_KEY = (KEY, buku['tahun_terbit'])
    data_perpustakaan.update({MULTI_KEY: buku})
    print(f"\n{'KEYS':<15} {'JUDUL BUKU':<22} {'PENULIS':<18} {'TAHUN':<6} {'TERAKHIR PINJAM':<17} {'STATUS':<10}")
    print("-" * 92)

    for key_buku in data_perpustakaan:
        KEYS_STR = f"{key_buku[0]}-{key_buku[1]}"
        
        JUDUL = data_perpustakaan[key_buku]['judul']
        PENULIS = data_perpustakaan[key_buku]['penulis']
        TAHUN = data_perpustakaan[key_buku]['tahun_terbit']
        PINJAM = data_perpustakaan[key_buku]['terakhir_pinjam'].strftime("%x")
        STATUS = data_perpustakaan[key_buku]['status']

        print(f"{KEYS_STR:<15} {JUDUL:<22} {PENULIS:<18} {TAHUN:<6} {PINJAM:<17} {STATUS:<10}")

    print("\n")
    is_done = input("Mau tambah buku lagi (y/n)? ").lower()
    if is_done == "n":
        break

print("\nAkhir dari program, terima kasih!")