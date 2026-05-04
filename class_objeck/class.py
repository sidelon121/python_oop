class Kampus:
    nama = ""
    alamat = ""
    email = ""
    phone = ""
    website = ""
    logo = ""
    tagline = ""
    deskripsi = ""
    visi = ""
    misi = ""

    def kampus_info(self):
        print(f"Nama kampus saya {self.nama}")
        print(f"Alamat kampus saya {self.alamat}")
        print(f"Email kampus saya {self.email}")
        print(f"Phone kampus saya {self.phone}")
        print(f"Website kampus saya {self.website}")
        print(f"Logo kampus saya {self.logo}")
        print(f"Tagline kampus saya {self.tagline}")
        print(f"Deskripsi kampus saya {self.deskripsi}")
        print(f"Visi kampus saya {self.visi}")
        print(f"Misi kampus saya {self.misi}")

class Mahasiswa:
    nama = ""
    nim = ""
    email = ""
    phone = ""
    address = ""
    city = ""
    state = ""
    zip = ""

    def pekenalkan(self):
        print(f"Nama saya {self.nama}")
        print(f"NIM saya {self.nim}")
        print(f"Email saya {self.email}")
        print(f"Phone saya {self.phone}")
        print(f"Address saya {self.address}")
        print(f"City saya {self.city}")
        print(f"State saya {self.state}")
        print(f"Zip saya {self.zip}")

    def hello(self, nama):
        print(f"Hello {nama} saya {self.nama}")

kampus1 = Kampus()
kampus1.nama = "Universitas Indonesia"
kampus1.alamat = "Jl. Raya No. 123, Jakarta"
kampus1.email = "universitas.indonesia@example.com"
kampus1.phone = "081234567890"
kampus1.website = "https://www.universitas.indonesia.ac.id"
kampus1.logo = "https://www.universitas.indonesia.ac.id/logo.png"
kampus1.tagline = "Universitas Indonesia"
kampus1.deskripsi = "Universitas Indonesia adalah universitas terbesar di Indonesia"
kampus1.visi = "Menjadi universitas terbesar di Indonesia"
kampus1.misi = "Menyediakan pendidikan tinggi berkualitas"

print(kampus1.nama)
print(kampus1.alamat)
print(kampus1.email)
print(kampus1.phone)
print(kampus1.website)
print(kampus1.logo)
print(kampus1.tagline)
print(kampus1.deskripsi)
print(kampus1.visi)
print(kampus1.misi)
kampus1.kampus_info()

print(type(kampus1))

mahasiswa1 = Mahasiswa()
mahasiswa1.nama = "John Doe"
mahasiswa1.nim = "1234567890"
mahasiswa1.email = "john.doe@example.com"
mahasiswa1.phone = "081234567890"
mahasiswa1.address = "Jl. Raya No. 123, Jakarta"
mahasiswa1.city = "Jakarta"
mahasiswa1.state = "DKI Jakarta"
mahasiswa1.zip = "12345"
print(mahasiswa1.nama)
print(mahasiswa1.nim)
print(mahasiswa1.email)
print(mahasiswa1.phone)
print(mahasiswa1.address)
print(mahasiswa1.city)
print(mahasiswa1.state)
print(mahasiswa1.zip)
print(mahasiswa1.pekenalkan())
mahasiswa1.hello("Ekon")
print(type(mahasiswa1))