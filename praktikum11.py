# program 11.1 
import datetime
mahasiswa1 = {
    'nama' : 'ucup sarucup',
    'nim' : '19022001',
    'sks_lulus' : 130,
    'beasiswa' : False,
    'lahir' : datetime.datetime(2001,4,10)
}

mahasiswa2 = {
    'nama' : 'azan magrib',
    'nim' : '19022002',
    'sks_lulus' : 140,
    'beasiswa' : True,
    'lahir' : datetime.datetime(2002,10,10)
}

Mahasiswa3 = {
      'nama': 'Slamet Dunia Akhirat',
      'nim' : '19022003',
      'sks_lulus' : 100,
      'beasiswa' : True,
      'lahir' : datetime.datetime(1977,5,10)
}

data_mahasiswa = {
    'MAH001' : mahasiswa1,
    'MAH002' : mahasiswa2,
    'MAH003' : Mahasiswa3
}

print(f"{'KEY' : <6} {'NAMA' : <6} {'SKS' : <3} {'Beasiswa' : <9} {'Lahir' : <10}")
print('-'*50)

for mahasiswa in data_mahasiswa :
    KEY = mahasiswa

    NAMA = data_mahasiswa[KEY]['nama']
    NIM = data_mahasiswa[KEY]['nim']
    SKS = data_mahasiswa[KEY]['sks_lulus']
    BEASISWA = data_mahasiswa[KEY]['beasiswa']
    LAHIR = data_mahasiswa[KEY]['lahir'].strftime('%x')

    print(f'{KEY : <6} {NAMA : <17} {SKS : <3} {BEASISWA : <9} {LAHIR : <10}')

# program 11.2
import datetime

mahasiswa_template = {
    'nama' : 'nama',
    'nim' : '0000000',
    'sks_lulus' : 0,
    'lahir' : datetime.datetime(1111, 1, 11)
}

data_mahasiswa = {}
print(f"{'SELAMAT DATANG' : ^20}")
print(f"{'DATA MAHASISWA' : ^20}")
print('-'*20)

mahasiswa = dict.fromkeys(mahasiswa_template.keys() )
print(mahasiswa)
mahasiswa['nama'] = input('Nama Mahasiswa : ')
mahasiswa['nim'] = input('Nim Mahasiswa : ')
mahasiswa['sks_lulus'] = int(input('SKS Lulus : '))
TAHUN_LAHIR = int(input('Tahun Lahir (YYYY) : '))
BULAN_LAHIR = int(input('Bulan Lahir (1-12) : '))
TANGGAL_LAHIR = int(input('Tanggal Lahir (1-31) : '))
mahasiswa['lahir'] = datetime.datetime(TAHUN_LAHIR,BULAN_LAHIR,TANGGAL_LAHIR)
print(mahasiswa)

# program 11.3
import datetime
import os
import string
import random

# template dict mhs
mahasiswa_template = {
    'nama' : 'nama',
    'nim' : '0000000000',
    'sks_lulus' : 0,
    'lahir' : datetime.datetime(1111, 1, 11)
}

data_mahasiswa = {}

while True :
    os.system('clear')
    print(f"{'selamat datang' : ^20}")
    print(f"{'data mahasiswa' : ^20}")
    print('-'*20)

    mahasiswa = dict.fromkeys(mahasiswa_template.keys())
    mahasiswa['nama'] = input('Nama Mahasiswa : ')
    mahasiswa['nim'] = input('Nim Mahasiswa : ')
    mahasiswa['sks_lulus'] = int(input('SKS Lulus : '))
    TAHUN_LAHIR = int(input('Tahun Lahir (YYYY) : '))
    BULAN_LAHIR = int(input('Bulan Lahir (1-12) : '))
    TANGGAL_LAHIR = int(input('Tanggal Lahir (1-31) : '))
    mahasiswa['lahir'] = datetime.datetime(TAHUN_LAHIR,BULAN_LAHIR,TANGGAL_LAHIR)

    KEY = ''. join ((random.choice(string.ascii_uppercase) for i in range (6)))
    data_mahasiswa.update({KEY : mahasiswa})

    # hilangkan beasiswa
    print(f"\n {'KEY' : <6} {'Nama' : <17} {'NIM' : <8} {'SKS Lulus' : <10} {'Tanggal Lahir' : <10}")
    print('-'*60)

    for mahasiswa in data_mahasiswa :
        KEY = mahasiswa
        NAMA = data_mahasiswa[KEY]['nama']
        NIM = data_mahasiswa[KEY]['nim']
        SKS = data_mahasiswa[KEY]['sks_lulus']
        LAHIR = data_mahasiswa[KEY]['lahir'].strftime('%x')

        print(f'{KEY:<6} {NAMA:<17} {NIM:<8} {SKS:^10} {LAHIR:^10}')

    print('\n')
    is_done = input('mau tambah lagi brewww (y/n) ? ')
    if is_done == 'n' :
        break

print('\n akhir dari program, terima kasih')



