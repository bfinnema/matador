
class Spiller(object):

    def __init__(self, navn, konto, farve, nummer):
        self.navn = navn
        self.konto = konto
        self.farve = farve
        self.nummer = nummer
        self.feltnr = 0
        self.slag = [0,0]
        self.antalToEns = 0
        self.totalAntalHuse = 0
        self.koebsPrisHuse = 0
        self.totalAntalGrunde = 0
        self.koebsPrisGrunde = 0
        self.antalGrupper = 0
        self.antalGrundePantsat = 0
        self.vaerdiPantsat = 0
        self.formue = 0
        self.faengslet = False
        self.antalRunderIFaengsel = 0
        self.erLigeKommetUd = False
        self.antalBenaadningsKort = 0
        self.proevLykkenRyk = 0
        self.prøvLykkenType = 0
        self.tilFelt = 1000
        self.faarStartPenge = True
        self.TilAlleDeAndre = False
        self.modtagFraDeAndre = False
        self.auktion = False
        self.bankerot = False
        self.skyldigBeløb = 0
        self.kreditor = None
        self.rekonstruerer = False
        self.harPasseretStart = False
        self.besked = "Spillet starter"
        self.spørgsmål = ""
        pass

    def beskedTilSpiller(self, besked):
        self.besked = besked
        pass

    def spørgsmålTilSpiller(self, spørgsmål):
        self.spørgsmål = spørgsmål
        pass

    def transaktion(self, beloeb):
        self.konto = self.konto + beloeb
        pass

    def betal(self, modtager, beloeb):
        print("Kreditor: %s, debitor: %s, beløb: %s" %(modtager.navn, self.navn, beloeb))
        self.transaktion(-beloeb)
        print("Debitors konto er nu på %s kr." %self.konto)
        modtager.transaktion(beloeb)
        print("Kreditors konto er nu %s kr." %modtager.konto)
        self.opdaterSpillerInfo()
        modtager.opdaterSpillerInfo()
        pass

    def koebGrund(self, grund, sælger):
        self.betal(sælger, grund.pris)
        self.totalAntalGrunde += 1
        self.koebsPrisGrunde += grund.pris
        self.opdaterSpillerInfo()
        grund.aendreEjer(self)
        grund.købsPris = grund.pris
        # print("Din konto er nu på %s kr." %self.konto)
        pass

    def saelgGrund(self, grund, køber, banken, salgsPris):
        if køber == banken:
            beløb = grund.pris*90/100 - grund.pantsaetningsVaerdi*grund.pantsat
            if grund.pantsat:
                print("%s er pantsat. Du får 90 procent af prisen minus pantsætningsværdien: %s kr." %(grund.navn, beløb))
            else:
                print("%s er ikke pantsat. Du får 90 procent af prisen: %s kr." %(grund.navn, beløb))
        else:
            beløb = salgsPris
        if grund.gruppe.ejer == grund.ejer:
            self.antalGrupper -= 1
            grund.gruppe.ejer = banken
        køber.betal(self, beløb)
        grund.aendreEjer(køber)
        grund.købsPris = salgsPris
        grund.gruppe.opdaterGruppe(køber)
        self.totalAntalGrunde -= 1
        self.koebsPrisGrunde -= grund.købsPris
        self.opdaterSpillerInfo()
        if grund.pantsat:
            if køber == banken:
                grund.pantsat = False
            else:
                køber.antalGrundePantsat += 1
                køber.vaerdiPantsat += grund.pantsaetningsVaerdi
            self.antalGrundePantsat -= 1
            self.vaerdiPantsat -= grund.pantsaetningsVaerdi
        køber.totalAntalGrunde += 1
        køber.koebsPrisGrunde += salgsPris
        køber.opdaterSpillerInfo()
        print("%s konto er nu på %s kr efter salg af %s til %s, som nu har %s kr." %(self.navn, self.konto, grund.navn, grund.ejer.navn, køber.konto))
        return beløb

    def pantsaetGrund(self, grund, banken):
        grund.pantsat = True
        self. antalGrundePantsat += 1
        banken.betal(self, grund.pantsaetningsVaerdi)
        # self.transaktion(grund.pantsaetningsVaerdi)
        self.vaerdiPantsat += grund.pantsaetningsVaerdi
        print("%s er nu pantsat og din konto er på %s kr." %(grund.navn, self.konto))
        pass

    def afPantsaetGrund(self, grund, banken):
        grund.pantsat = False
        self. antalGrundePantsat -= 1
        self.betal(banken, grund.pantsaetningsVaerdi)
        # self.transaktion(-grund.pantsaetningsVaerdi)
        self.vaerdiPantsat -= grund.pantsaetningsVaerdi
        print("%s er nu afpantsat og din konto er på %s kr." %(grund.navn, self.konto))
        pass

    def opdaterSpillerInfo(self):
        self.formue = self.konto + self.koebsPrisGrunde + self.koebsPrisHuse - self.vaerdiPantsat
        pass
    