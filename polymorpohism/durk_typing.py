class mobil:
    def start(self):
        print("Menyalakan mesin mobil")
class motor:
    def start(self):
        print("Menyalakan mesin motor")
class truk:
    def start(self):
        print("Menyalakan mesin truk")
        
def menyalakan_kendaraan(kendaraan):
    kendaraan.start()
list_kendaraan = [
    mobil(),
    motor(),
    truk(),
]

for kendaraan in list_kendaraan:
    menyalakan_kendaraan(kendaraan)