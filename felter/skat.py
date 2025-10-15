from felter.felt import Felt

class Skat(Felt):

    def __init__(self, navn, farve, fontFarve, feltType, traekProcent, maxSkat):
        super().__init__(navn, farve, fontFarve, feltType)
        self.traekProcent = traekProcent
        self.maxSkat = maxSkat
        self.samletProvenu = 0
        pass

    def landet(self, sp, terningSum, banken):
        skatAfKonto = int(self.traekProcent/100 * sp.konto)
        if skatAfKonto < self.maxSkat:
            skat = skatAfKonto
        else:
            skat = self.maxSkat
        print("Skat: %s procent eller maksimalt %s kr." %(self.traekProcent, self.maxSkat))
        print("Du skal betale %s kr. Din konto før skat: %s." %(skat, sp.konto))
        sp.beskedTilSpiller("Skat: %s procent eller maksimalt %s kr. Du skal betale %s kr. Din konto før skat: %s." %(self.traekProcent, self.maxSkat, skat, sp.konto))
        self.samletProvenu = self.samletProvenu + skat
        return banken, skat, 0

    def hentFeltEgenskaber(self):
        feltEgenskaber = []
        feltEgenskaber.append({"nøgle": "Navn", "værdi": self.navn})
        feltEgenskaber.append({"nøgle": "Trækprocent", "værdi": self.traekProcent})
        feltEgenskaber.append({"nøgle": "maxSkat", "værdi": self.maxSkat})
        beskrivelse = "Når De lander på dette felt, skal De betale %s procent af Deres konto eller maksimalt %s kr." %(self.traekProcent, self.maxSkat)
        return feltEgenskaber, beskrivelse
