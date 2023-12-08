from felter.grund import Grund

class Bryggeri(Grund):
    def __init__(self, navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe):
        super().__init__(navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe)
        pass

    def beregnLeje(self, sp, slag):
        if self.pantsat:
            return 0
        else:
            antal = 0
            for deltager in self.gruppe.deltagere:
                if deltager.ejer == sp:
                    antal = antal + 1
            return self.leje[0] * antal * slag
        pass
