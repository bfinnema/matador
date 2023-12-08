from felter.felt import Felt
from spiller import Spiller

class Skat(Felt):

    def __init__(self, navn, farve, fontFarve, feltType, traekProcent, maxSkat):
        super().__init__(navn, farve, fontFarve, feltType)
        self.traekProcent = traekProcent
        self.maxSkat = maxSkat
        self.samletProvenu = 0
        pass

    def landet(self, sp, terningSum, banken):
        skatAfKonto = self.traekProcent/100 * sp.konto
        if skatAfKonto < self.maxSkat:
            skat = skatAfKonto
        else:
            skat = self.maxSkat
        print("Skat: %s procent eller maksimalt %s kr." %(self.traekProcent, self.maxSkat))
        print("Du skal betale %s kr. Din konto før skat: %s." %(skat, sp.konto))
        sp.beskedTilSpiller("Skat: %s procent eller maksimalt %s kr. Du skal betale %s kr. Din konto før skat: %s." %(self.traekProcent, self.maxSkat, skat, sp.konto))
        """ sp.transaktion(-skat)
        print("Din konto efter skat: %s." %(sp.konto)) """
        self.samletProvenu = self.samletProvenu + skat
        return self.LaesFeltType(), skat, False
