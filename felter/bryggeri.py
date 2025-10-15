from felter.grund import Grund

class Bryggeri(Grund):
    def __init__(self, navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe):
        super().__init__(navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe)
        pass

    def beregnLeje(self, sp, slag):
        if self.pantsat:
            return 0
        else:
            antal = 0
            for deltager in self.gruppe.deltagere:
                if deltager.ejer == sp:
                    antal = antal + 1
            return self.leje[0] * antal * slag
        pass

    def hentFeltEgenskaber(self):
        def beregnLeje(ejerAntal, slag):
            return self.leje[0] * ejerAntal * slag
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
        feltEgenskaber.append({"nøgle": "Min. leje", "værdi": beregnLeje(1, 1)})
        feltEgenskaber.append({"nøgle": "Max. leje", "værdi": beregnLeje(2, 12)})
        beskrivelse = "Bryggeri"
        return feltEgenskaber, beskrivelse
