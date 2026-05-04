class bank_account:
    nama = ""
    saldo = 0

    def __init__(self, nama, saldo):
        if saldo < 0:
            raise ValueError("Saldo tidak boleh kurang dari 0")

nama = input("Masukkan nama: ")
saldo = int(input("Masukkan saldo: "))
bank_account(nama, saldo)
print(f"Nama: {nama}")
print(f"Saldo: {saldo}")