from felter.felt import Felt

class Faengsel(Felt):

    def __init__(self, navn, farve, fontFarve, feltType, kaution):
        super().__init__(navn, farve, fontFarve, feltType)
        self.kaution = kaution
        pass

    def forblivFængslet(self, sp):
        sp.antalRunderIFaengsel += 1
        sp.beskedTilSpiller("Du har siddet i fængsel i %s runder" %sp.antalRunderIFaengsel)
        print("Du skal fortsat sidde i fængsel")
        pass

    def benådning(self, sp):
        self.loeslades(sp)
        sp.antalBenaadningsKort -= 1
        t = "Du brugte et benådningskort og har nu %s tilbage" %sp.antalBenaadningsKort
        print(t)
        sp.beskedTilSpiller(t)
        pass

    def løsladModKaution(self, sp, banken):
        t = f"Du løslades mod kaution."
        sp.beskedTilSpiller(t)
        print(t)
        self.loeslades(sp)
        sp.betal(banken, self.kaution)
        print("Du betalte kaution")
        pass

    def loeslades(self, sp):
        sp.faengslet = False
        sp.faarStartPenge = True
        sp.proevLykkenRyk = 0
        sp.erLigeKommetUd = True
        sp.antalRunderIFaengsel = 0

    def hentFeltEgenskaber(self):
        feltEgenskaber = []
        feltEgenskaber.append({"nøgle": "Navn", "værdi": self.navn})
        feltEgenskaber.append({"nøgle": "Kaution", "værdi": self.kaution})
        beskrivelse = "Fængsel"
        return feltEgenskaber, beskrivelse
