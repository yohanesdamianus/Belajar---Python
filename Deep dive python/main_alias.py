#membuat alias dalam dengan syntax as
#Belajar Python video 55 - membuat module
from matematika import tambah as n # syntax as bisa digunakan untuk menggantikan nama dari luar file 
from matematika import kali as o#untuk membedakkan atau memudahkan nama
from matematika import pangkat as p

#as bsa digunakan di tempat apa saja lee
import matematika as math

hasil_tambah = n(1,2,3,4,5)
print (f"hasil_tambah adalah {hasil_tambah}")

hasil_kali = o(1,2,3,4,5)
print (f"hasil_kali adalah {hasil_kali}")

perpangkatan = p(3)
print (f'hasil perpangkatan = {perpangkatan(5)}')


