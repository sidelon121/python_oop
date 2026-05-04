class Mahasiswa:
    def __init__(self, nama, nim, umur):
        self.nama = nama
        self.nim = nim
        self.umur = umur
        self.nilai = [80, 90, 85]

    # Representasi objek
    def __str__(self):
        return f"Mahasiswa: {self.nama} ({self.nim})"

    def __repr__(self):
        return f"Mahasiswa(nama='{self.nama}', nim='{self.nim}', umur={self.umur})"

    # Perbandingan
    def __eq__(self, other):
        return self.nim == other.nim

    def __lt__(self, other):
        return self.umur < other.umur

    def __le__(self, other):
        return self.umur <= other.umur

    def __gt__(self, other):
        return self.umur > other.umur

    def __ge__(self, other):
        return self.umur >= other.umur

    # Operator matematika
    def __add__(self, other):
        return sum(self.nilai) + sum(other.nilai)

    # Fungsi len() → jumlah nilai
    def __len__(self):
        return len(self.nilai)

    # Fungsi in → cek nama ada dalam string
    def __contains__(self, item):
        return item.lower() in self.nama.lower()

    # Objek dipanggil seperti fungsi
    def __call__(self):
        return f"Halo, saya {self.nama} dengan NIM {self.nim}"

    # Akses atribut dinamis
    def __getattr__(self, name):
        return f"Atribut '{name}' tidak ditemukan."

    # Akses item seperti list
    def __getitem__(self, index):
        return self.nilai[index]

    def __setitem__(self, index, value):
        self.nilai[index] = value

    # Context manager (with)
    def __enter__(self):
        print("Objek Mahasiswa dibuka.")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Objek Mahasiswa ditutup.")

    # Destructor
    def __del__(self):
        print(f"Objek {self.nama} dihapus dari memori.")


# =====================================
# UJI COBA SEMUA DUNDER METHOD
# =====================================
m1 = Mahasiswa("Farhan", "123", 17)
m2 = Mahasiswa("Akmal", "456", 18)

print("1️⃣ __str__ :", m1)
print("2️⃣ __repr__ :", repr(m1))
print("3️⃣ __eq__ :", m1 == m2)
print("4️⃣ __lt__ :", m1 < m2)
print("5️⃣ __add__ :", m1 + m2)
print("6️⃣ __len__ :", len(m1))
print("7️⃣ __contains__ :", "far" in m1)
print("8️⃣ __call__ :", m1())
print("9️⃣ __getitem__ :", m1[0])
print("🔟 __setitem__ :", end=" "); m1[1] = 95; print(m1.nilai)
print("1️⃣1️⃣ __getattr__ :", m1.alamat)

print("\n🧠 Test context manager:")
with m1 as obj:
    print("Sedang di dalam blok with:", obj.nama)
