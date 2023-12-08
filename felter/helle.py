from felter.felt import Felt
from spiller import Spiller

class Helle(Felt):

    def __init__(self, navn, farve, fontFarve, feltType, gevinst):
        super().__init__(navn, farve, fontFarve, feltType)
        self.gevinst = gevinst
        pass

    def landet(self, sp, terningSum, banken):
        print("Du lander på Helle og får overført %s" %self.gevinst)
        self.beskedTilSpiller("Du lander på Helle og får overført %s" %self.gevinst)
        banken.betal(sp, self.gevinst)
        return self.LaesFeltType(), 0, False
