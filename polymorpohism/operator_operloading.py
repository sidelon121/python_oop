class nanas:
    def __init__(self, jumlah):
        self.jumlah = jumlah
    def __add__(self, other):
        return nanas(self.jumlah + other.jumlah)
    def __str__(self):
        return f"Jumlah nanas adalah {self.jumlah}"
nanas1 = nanas(19)
nanas2 = nanas(10)
nanas3 = nanas1 + nanas2
print(nanas3)

class buah:
    def __init__(self, buah):
        self.nama = buah
    def __eq__(self, value):
        return self.nama == value.nama
    def __ne__(self, value):
        return self.nama != value.nama
buah1 = buah("apel")
buah2 = buah("jeruk")
buah3 = buah("apel")
if buah1 == buah3:
    print("Buah 1 dan Buah 3 adalah sama")    
elif buah1 != buah2:
    print("Buah 1 dan Buah 2 adalah berbeda")
elif buah2 != buah3:
    print("Buah 2 dan Buah 3 adalah berbeda")
else:
    print("Tidak ada buah")
