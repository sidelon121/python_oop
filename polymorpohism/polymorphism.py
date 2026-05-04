class hewan :
    def __init__(self, nama):
        self.nama = nama
    def suara(self):
        print(f"{self.nama} mengeluarkan suara")
    
class monyet(hewan):
    def suara(self):
        print(f"{self.nama} mengeluarkan suara ooh ooh ooh")
class anjing(hewan):
    def suara(self):
        print(f"{self.nama} mengeluarkan suara guk guk")
    
class bagong(hewan):
    def suara(self):
        print(f"{self.nama} mengeluarkan suara ngok ngok")
    
hewan_list = [
    monyet("wiwi"), 
    anjing("wowo"),
    bagong("opung")
] 
for hewan in hewan_list:
    (hewan.suara())
    
    
