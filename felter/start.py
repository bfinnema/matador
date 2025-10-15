from felter.felt import Felt

class Start(Felt):

    def __init__(self, navn, farve, fontFarve, feltType, gevinst):
        super().__init__(navn, farve, fontFarve, feltType)
        self.gevinst = gevinst
        pass

    def passerer(self, sp, banken):
        if sp.faarStartPenge:
            banken.betal(sp, self.gevinst)
            # sp.transaktion(self.gevinst)
            sp.harPasseretStart = True
            print("Du passerer Start og får %s kr. Din konto er nu på %s kr." %(self.gevinst, sp.konto))
            sp.beskedTilSpiller("Du passerer Start og får %s kr. Din konto er nu på %s kr." %(self.gevinst, sp.konto))
        else:
            print("Du passerer Start men får ikke startpenge")
            sp.beskedTilSpiller("Du passerer Start men får ikke startpenge")
        pass

    def hentFeltEgenskaber(self):
        feltEgenskaber = []
        feltEgenskaber.append({"nøgle": "Navn", "værdi": self.navn})
        feltEgenskaber.append({"nøgle": "Udbetaling", "værdi": self.gevinst})
        beskrivelse = "Når De passerer Start udbetaler banken %s kr." %(self.gevinst)
        return feltEgenskaber, beskrivelse
