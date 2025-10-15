class Felt(object):

    def __init__(self, navn, farve, fontFarve, feltType):
        self.navn = navn
        self.farve = farve
        self.fontFarve = fontFarve
        self.feltType = feltType
        pass

    def passerer(self, sp, banken):
        print("%s passerer %s." %(sp.navn, self.navn))
        pass

    def landet(self, sp, terningSum, banken):
        print("%s er landet på %s af typen %s." %(sp.navn, self.navn, self.feltType))
        return banken, 0, 0

    def LaesFeltType(self):
        return self.feltType

    def hentFeltEgenskaber(self):
        feltEgenskaber = []
        return feltEgenskaber
