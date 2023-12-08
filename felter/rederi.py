from felter.grund import Grund

class Rederi(Grund):
    def __init__(self, navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe):
        super().__init__(navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe)
        pass

    def beregnLeje(self, sp, slag):
        if self.pantsat:
            return 0
        else:
            ejerAntal = 0
            for deltagerFelt in self.gruppe.deltagere:
                if deltagerFelt.ejer == sp:
                    ejerAntal = ejerAntal + 1
            if ejerAntal > 0:
                return self.leje[ejerAntal-1]
            else:
                return 0
        pass
