#Belajar Python video 55 - membuat module
import matematika

hasil_kali = matematika.tambah(1,2,3,4,5)
print (f"hasil_kali adalah {hasil_kali}")

perpangkatan = matematika.pangkat(3)
print (f'hasil perpangkatan = {perpangkatan(5)}')

#cara lebih elegan
center = "cara elegan"
print (f"{center:-^20}")
import matematika  #untuk mengambi semua data yang ada di luar data .py

hasil_tambah = matematika.tambah(1,2,3,4,5)
print (f"hasil_tambah adalah {hasil_tambah}")

hasil_kali = matematika.kali(1,2,3,4,5)
print (f"hasil_kali adalah {hasil_kali}")

perpangkatan = matematika.pangkat(3)
print (f'hasil perpangkatan = {perpangkatan(5)}')

#cara lebih elegan
print (10* "-" + "Cara lain" + 10* "-")
import matematika#untuk mengambi semua data yang ada di luar data .py

hasil_tambah = matematika.tambah(1,2,3,4,5)
print (f"hasil_tambah adalah {hasil_tambah}")

hasil_kali = matematika.kali(1,2,3,4,5)
print (f"hasil_kali adalah {hasil_kali}")

perpangkatan = matematika.pangkat(3)
print (f'hasil perpangkatan = {perpangkatan(5)}')

'''mengambil package'''

import time
t_start = time.time()

import sains

hasil_tambah = sains.belajar.hitung(1,2,3,4)
print(f"hasil tambah dari package = {hasil_tambah}")
t_end = time.time()
print(f"waktu eksekusi adalah = {t_end - t_start}")

#cara lain untuk mengambil package
from sains import fisika
hasil_fisika = fisika.gaya(10,5)
print (f"gaya adalah {hasil_fisika}")

#atau cara yang lain lagi
from sains.fisika import gaya as hitungan
gaya = hitungan(20,10)
print (f"gaya adalah {gaya}")


import sains
hitung_tambah = sains.belajar.hitung(10,8,5,6)
print(f"hasil tambah adalah {hitung_tambah}")

hitung_fisika = sains.fisika.gaya(12,12.5)
print( f"hasil hitung fisika adalah {hitung_fisika}")

'''memanggil module pada anak pycache matematika'''