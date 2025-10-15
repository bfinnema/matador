from terning import Terning

class RafleBaeger(object):

    def __init__(self, antalTerninger):
        self.antalTerninger = antalTerninger
        self.terninger = []
        for _ in range(antalTerninger):
            t = Terning()
            self.terninger.append(t)
        pass

    def ryst(self):
        terningSum = 0
        toEns = False
        terningKast = []
        for t in self.terninger:
            t.kast()
            terningSum += t.vaerdi
            terningKast.append(t.vaerdi)
        if self.antalTerninger == 2:
            # terningSum = self.terninger[0].vaerdi + self.terninger[1].vaerdi
            # print("Du slog %s og %s, ialt %s." %(self.terninger[0].vaerdi, self.terninger[1].vaerdi, terningSum))
            if self.terninger[0].vaerdi == self.terninger[1].vaerdi:
                toEns = True
                print("Der var sgu to ens!!")
        return terningKast, terningSum, toEns

    