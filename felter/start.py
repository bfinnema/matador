from felter.felt import Felt
from spiller import Spiller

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
