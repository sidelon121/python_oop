class kendaraan:
    def __init__(self, merk, warna):
        self.merk = merk
        self.warna = warna
        
    def info(self):
        print(f"Mobil ini adalah {self.merk} dengan warna {self.warna}")
    
    def jalan(self):
        print("Mobil berjalan")
        
class mobil(kendaraan):
    def __init__(self, merk, warna, jumlah_pintu):
        super().__init__(merk, warna)
        self.jumlah_pintu = jumlah_pintu
    def jalan(self):
        print("Mobil brjalan dengan kecepatan tinggi")
        
mobil = mobil("Karimun", "Abu-abu", 4)
mobil.info() 
print("jumlah pintu:", mobil.jumlah_pintu, "pintu")
mobil.jalan()

#multilevel inheritance
class makanan:
    def __init__(self):
        self.nama = "Nasi Goreng"
    def info(self):
        print(f"Nama makanan ini adalah {self.nama}")
        
class makanan_berkuah(makanan):
    def __init__(self):
        super().__init__()
        self.nama = "Capcay"
        self.kuah = True
    def info(self):
        return super().info()
    
class makanan_berkuah_pedas(makanan_berkuah):
    def __init__(self):
        super().__init__()
        self.nama = "Seblak"
        self.pedas = True
    def info(self):
        return super().info()
    
makanan1 = makanan()
makanan1.info()
makanan2 = makanan_berkuah()
makanan2.info()
makanan3 = makanan_berkuah_pedas()
makanan3.info()

#multiple inheritance

class harimau:
    def harimau(self):
        print("Harimau adalah binatang buas yang memiliki cakar tajam dan kemampuan berburu yang luar biasa.")
        
class singa:
    def singa(self):
        print("Singa adalah raja hutan yang memiliki surai lebat dan suara yang menggelegar.")

class hewan(harimau, singa):
    def hewan(self):
        print("Ini adalah sifat harimau dan singa.")
        
hewan = hewan()
hewan.harimau()
hewan.singa()
hewan.hewan()