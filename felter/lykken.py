from felter.felt import Felt

class Lykken(Felt):

    def __init__(self, navn, farve, fontFarve, feltType):
        super().__init__(navn, farve, fontFarve, feltType)
        pass

    def landet(self, sp, terningSum, banken):
        print("Lykken felt. Du er landet på Prøv Lykken")
        return banken, 0, 0

    def hentFeltEgenskaber(self):
        feltEgenskaber = []
        feltEgenskaber.append({"nøgle": "Navn", "værdi": self.navn})
        beskrivelse = "Prøv Lykken"
        return feltEgenskaber, beskrivelse
