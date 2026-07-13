class Fan:
    def __init__(self, nomi, oqituvchi, haftalik_soat):
        self.nomi = nomi
        self.oqituvchi = oqituvchi
        self.haftalik_soat = haftalik_soat

    def malumot(self):
        print("Fan:", self.nomi)
        print("O'qituvchi:", self.oqituvchi)
        print("Haftalik soat:", self.haftalik_soat)



matematika = Fan("Matematika", "elnura", 5)
ingliz_tili = Fan("Ingliz tili", "dinara", 4)


matematika.malumot()
ingliz_tili.malumot()
