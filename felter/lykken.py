from felter.felt import Felt
from spiller import Spiller

class Lykken(Felt):

    def __init__(self, navn, farve, fontFarve, feltType):
        super().__init__(navn, farve, fontFarve, feltType)
        pass

    def landet(self, sp, terningSum, banken):
        print("Du er landet på Prøv Lykken")
        return self.LaesFeltType(), 0, False
