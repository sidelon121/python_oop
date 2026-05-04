class bank_account:
    nama = ''
    belace = 0
    active = True
    
    def __init__(self, nama, belace=0):
        self.nama = nama
        self.belace = belace
        
    @classmethod
    def account(cls, nama, belace=0):
        result = cls(nama, belace)
        result.active = False
        return result
    
bank_account1 = bank_account("Ezra", 1000)
print(f"Nama: {bank_account1.nama} Belace: {bank_account1.belace} Active: {bank_account1.active}")
bank_account2 = bank_account.account("Alfian", 2000)
print(f"Nama: {bank_account2.nama} Belace: {bank_account2.belace} Active: {bank_account2.active}")
