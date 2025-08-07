import sains
hasil_tambah = sains.belajar.hitung(3,6,1,5,8)
print (f"\nhasil tambah adalah {hasil_tambah}")

hasil_kali = sains.belajar.kali(3,9)
print(f"\nhasil dari kali adalah {hasil_kali}")

hasil_gaya = sains.fisika.gaya(3,10)
print (f"\nhasil dari gaya adalah {hasil_gaya}")

#memanggil data dari anak package dengan cara panjang
import sains.anak.basic
tambahan = sains.anak.basic.tambah(1,9,10,8,5,3)
print (f"\nhasil dari penjumlahannya adlaah {tambahan}")

#memanggil data dari anak package dengan cara simpel
import sains
hasil_anak = sains.anak.basic.tambah(2,4,5,6,7)
print(f"\nhasil dari penjumlahannya adalah {hasil_anak}")

hasil_lain = sains.anak.scientific.pangkat(2)(3)
print(f"hasil dari perpangkatany adlaah {hasil_lain}")