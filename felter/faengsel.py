from felter.felt import Felt
from spiller import Spiller

class Faengsel(Felt):

    def __init__(self, navn, farve, fontFarve, feltType, kaution):
        super().__init__(navn, farve, fontFarve, feltType)
        self.kaution = kaution
        pass

    def faengselsRunde(self, sp, toEns):
        sp.antalRunderIFaengsel += 1
        sp.besked = "Du har siddet i fængsel i %s runder" %sp.antalRunderIFaengsel
        print(sp.besked)
        if toEns:
            print("Du slog to ens og løslades derfor.")
            self.loeslades(sp)
        elif sp.antalBenaadningsKort > 0 and input("Vil du bruge et benådningskort for at komme ud?") in ("y", "j", "yes", "ja", "Y", "J", "Yes", "Ja"):
            self.loeslades(sp)
            sp.antalBenaadningsKort -= 1
            print("Du brugte et benådningskort og har nu %s tilbage" %sp.antalBenaadningsKort)
        elif input("Vil du betale %s for at komme ud?" %self.kaution) in ("y", "j", "yes", "ja", "Y", "J", "Yes", "Ja"):
            self.loeslades(sp)
            sp.transaktion(-self.kaution)
            print("Du betalte kaution")
        elif sp.antalRunderIFaengsel > 2:
            print("Du har siddet i fængsel i det maksimale antal runder: %s" %sp.antalRunderIFaengsel)
            self.loeslades(sp)
            sp.transaktion(-self.kaution)
            print("Du betalte kaution")
        else:
            print("Du skal fortsat sidde i fængsel")

    def loeslades(self, sp):
        sp.faengslet = False
        sp.faarStartPenge = True
        sp.proevLykkenRyk = 0
        sp.erLigeKommetUd = True
        sp.antalRunderIFaengsel = 0
