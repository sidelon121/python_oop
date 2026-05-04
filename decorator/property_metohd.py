class Category:
    _nama = ''
    def set_nama(self, nama):
        if nama == "":
            raise ValueError("Nama tidak boleh kosong")
        self._nama = nama
    def get_nama(self):
        return self._nama
    
Category1 = Category()
Category1.set_nama("Elektronik")
print("Nama kategori:", Category1.get_nama())


class Category:
    _nama = ''
    @property
    def nama(self):
        return self._nama
    
    @nama.setter
    def nama(self, nama):
        if nama == "":
            raise ValueError("Nama tidak boleh kosong")
        self._nama = nama
    
Category1 = Category()
Category1.nama = "Makanan"
print("Nama kategori:", Category1.nama)