from felter.grund import Grund

class Rederi(Grund):
    def __init__(self, navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe):
        super().__init__(navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe)
        self.dobbeltLeje = False
        pass

    def beregnLeje(self, sp, slag):
        if self.pantsat:
            return 0
        else:
            ejerAntal = 0
            for deltagerFelt in self.gruppe.deltagere:
                if deltagerFelt.ejer == sp:
                    ejerAntal = ejerAntal + 1
            if ejerAntal > 0:
                faktor = 1 + 1*self.dobbeltLeje
                self.dobbeltLeje = False
                return self.leje[ejerAntal-1] * faktor
            else:
                return 0
        pass

    def hentFeltEgenskaber(self):
        def beregnLeje(ejerAntal):
            return self.leje[ejerAntal-1]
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
        feltEgenskaber.append({"nøgle": "Leje ved ejerskab af 1", "værdi": beregnLeje(1)})
        feltEgenskaber.append({"nøgle": "Leje ved ejerskab af 2", "værdi": beregnLeje(2)})
        feltEgenskaber.append({"nøgle": "Leje ved ejerskab af 3", "værdi": beregnLeje(3)})
        feltEgenskaber.append({"nøgle": "Leje ved ejerskab af 4", "værdi": beregnLeje(4)})
        beskrivelse = "Bryggeri"
        return feltEgenskaber, beskrivelse
