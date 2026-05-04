class bankaccount:
    __no = ""
    __belance = 10
    
    def __init__(self, no):
        self.__no = no
    
    @property
    def get_belance(self):
        return self.__belance
    
    @property
    def no(self):
        return self.__no
    
    def topup_belance(self, omount):
        self.__belance += omount
        
    def cashout(self, omount):
        if omount > self.__belance:
            raise ValueError("Belance tidak cukup")
        self.__belance -= omount
        
bankaccount1 = bankaccount("Ezra")
bankaccount1.topup_belance(9000)
bankaccount1.cashout(500)
print(f"Nama: {bankaccount1.no} Belance: {bankaccount1.get_belance}")

