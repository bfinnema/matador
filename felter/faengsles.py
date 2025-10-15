from felter.felt import Felt

class Faengsles(Felt):

    def __init__(self, navn, farve, fontFarve, feltType):
        super().__init__(navn, farve, fontFarve, feltType)
        pass

    def landet(self, sp, terningSum, banken):
        sp.besked = "Du fængsles og skal rykke til fængslet. Du får ikke startpenge."
        print(sp.besked)
        sp.tilFelt = 10
        sp.faarStartPenge = False
        sp.proevLykkenRyk = 1
        sp.faengslet = True
        return banken, 0, 5   # landetStatus = 5. De fængsles

    def hentFeltEgenskaber(self):
        feltEgenskaber = []
        feltEgenskaber.append({"nøgle": "Navn", "værdi": self.navn})
        beskrivelse = "De fængsles"
        return feltEgenskaber, beskrivelse
