from felter.grund import Grund

class Gade(Grund):
    def __init__(self, navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe, husPris):
        super().__init__(navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe)
        self.antalHuse = 0
        self.husPris = husPris
        pass

    def beregnLeje(self, sp, slag):
        if self.pantsat:
            return 0
        else:
            if self.gruppe.ejer == self.ejer and self.antalHuse == 0:
                return 2 * self.leje[self.antalHuse]
            else:
                return self.leje[self.antalHuse]

    def bygHus(self, sp, banken):
        # sp.transaktion(-self.husPris)
        sp.betal(banken, self.husPris)
        self.antalHuse += 1
        sp.totalAntalHuse += 1
        sp.koebsPrisHuse += self.husPris
        print("Du bygger hus på %s for %s kr. Der er nu %s huse på grunden." %(self.navn, self.husPris, self.antalHuse))
        sp.opdaterSpillerInfo()
        pass

    def saelgHus(self, sp, banken):
        if self.antalHuse > 0:
            self.antalHuse -= 1
            banken.betal(sp, int(self.husPris/2))
            sp.koebsPrisHuse -= self.husPris
            sp.totalAntalHuse -= 1
            sp.opdaterSpillerInfo()
            print("Du solgte et hus på %s for %s kr. Der er nu %s huse på grunden." %(self.navn, int(self.husPris/2), self.antalHuse))
        else:
            print(f"Der er ikke nogen huse at sælge på {self.navn}")
        pass

    def hentFeltEgenskaber(self):
        def beregnLeje(antalHuse, ejerGruppe):
            if ejerGruppe and antalHuse == 0:
                return 2 * self.leje[antalHuse]
            else:
                return self.leje[antalHuse]
        if self.pantsat:
            p = "Ja"
        else:
            p = "Nej"
        feltEgenskaber = []
        feltEgenskaber.append({"nøgle": "Navn", "værdi": self.navn})
        feltEgenskaber.append({"nøgle": "Ejer", "værdi": self.ejer.navn})
        feltEgenskaber.append({"nøgle": "Gruppe", "værdi": self.gruppe.navn})
        feltEgenskaber.append({"nøgle": "Pris", "værdi": self.pris})
        feltEgenskaber.append({"nøgle": "Pris ved retur", "værdi": self.returPris})
        feltEgenskaber.append({"nøgle": "Pantsat", "værdi": p})
        feltEgenskaber.append({"nøgle": "Pantsætningsværdi", "værdi": self.pantsaetningsVaerdi})
        feltEgenskaber.append({"nøgle": "Pris per hus", "værdi": self.husPris})
        feltEgenskaber.append({"nøgle": "Antal Huse", "værdi": self.antalHuse})
        feltEgenskaber.append({"nøgle": "Leje, 0 huse", "værdi": beregnLeje(0, False)})
        feltEgenskaber.append({"nøgle": "Leje, 0 huse, ejer gruppe", "værdi": beregnLeje(0, True)})
        feltEgenskaber.append({"nøgle": "Leje, 1 hus", "værdi": beregnLeje(1, True)})
        feltEgenskaber.append({"nøgle": "Leje, 2 huse", "værdi": beregnLeje(2, True)})
        feltEgenskaber.append({"nøgle": "Leje, 3 huse", "værdi": beregnLeje(3, True)})
        feltEgenskaber.append({"nøgle": "Leje, 4 huse", "værdi": beregnLeje(4, True)})
        feltEgenskaber.append({"nøgle": "Leje, hotel", "værdi": beregnLeje(5, True)})
        beskrivelse = "Gade"
        return feltEgenskaber, beskrivelse
