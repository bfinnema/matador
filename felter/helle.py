from felter.felt import Felt

class Helle(Felt):

    def __init__(self, navn, farve, fontFarve, feltType, gevinst):
        super().__init__(navn, farve, fontFarve, feltType)
        self.gevinst = gevinst
        pass

    def landet(self, sp, terningSum, banken):
        print("Du lander på Helle og får overført %s kr." %self.gevinst)
        sp.beskedTilSpiller("Du lander på Helle og får overført %s kr." %self.gevinst)
        banken.betal(sp, self.gevinst)
        return banken, 0, 0

    def hentFeltEgenskaber(self):
        feltEgenskaber = []
        feltEgenskaber.append({"nøgle": "Navn", "værdi": self.navn})
        feltEgenskaber.append({"nøgle": "Udbetaling", "værdi": self.gevinst})
        beskrivelse = "Parkering"
        return feltEgenskaber, beskrivelse
