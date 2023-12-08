from felter.grund import Grund

class Gade(Grund):
    def __init__(self, navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe, husPris):
        super().__init__(navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe)
        self.antalHuse = 0
        self.husPris = husPris
        self.pantsat = False
        self.pantsaetningsVaerdi = pris/2
        pass

    def beregnLeje(self, sp, slag):
        if self.pantsat:
            return 0
        else:
            if self.gruppe.ejer == self.ejer and self.antalHuse == 0:
                return 2 * self.leje[self.antalHuse]
            else:
                return self.leje[self.antalHuse]

    def bygHus(self, sp):
        sp.transaktion(-self.husPris)
        self.antalHuse += 1
        sp.totalAntalHuse += 1
        sp.koebsPrisHuse += self.husPris
        print("Du bygger hus på %s for %s kr. Der er nu %s huse på grunden." %(self.navn, self.husPris, self.antalHuse))
        sp.opdaterSpillerInfo()
        pass

    def saelgHus(self, sp):
        self.antalHuse -= 1
        sp.transaktion(self.husPris/2)
        sp.koebsPrisHuse -= self.husPris
        pass