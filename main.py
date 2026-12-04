class kitob:
    def __init__(self, nomi, muallif, yil):
        self.nomi = nomi
        self.muallif = muallif

    def chegirma(self, narx):
        chegirma_narxi = narx * 0.9  # 10% chegirma
        return chegirma_narxi

    def chop_et(self):
        print(f"Kitob nomi: {self.nomi}")
        print(f"Muallif: {self.muallif}")

k = kitob("otkan kunlar", "Abdulla Qodiriy", 1932)
k.chop_et()
print(k.chegirma(10))