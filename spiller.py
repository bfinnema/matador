
class Spiller(object):

    def __init__(self, navn, konto, farve):
        self.navn = navn
        self.konto = konto
        self.farve = farve
        self.feltnr = 0
        self.slag = 0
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
        self.tilFelt = 1000
        self.faarStartPenge = True
        self.TilAlleDeAndre = False
        self.modtagFraDeAndre = False
        self.auktion = False
        self.bankerot = False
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
        # self.transaktion(-grund.pris)
        self.totalAntalGrunde += 1
        self.koebsPrisGrunde += grund.pris
        # print("Din konto er nu på %s kr." %self.konto)
        pass

    def saelgGrund(self, grund, køber, salgsPris):
        if køber.navn == "Banken":
            beløb = grund.pris*90/100 - grund.pantsaetningsVaerdi*grund.pantsat
            if grund.pantsat:
                print("%s er pantsat. Du får 90 procent af prisen minus pantsætningsværdien: %s kr." %(grund.navn, beløb))
            else:
                print("%s er ikke pantsat. Du får 90 procent af prisen: %s kr." %(grund.navn, beløb))
        else:
            beløb = salgsPris
        køber.betal(self, beløb)
        grund.aendreEjer(køber)
        grund.gruppe.opdaterGruppe(køber)
        self.koebsPrisGrunde -= grund.pris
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
    
    def spillerMenu(self):
        print("")
        print("Hvad gør vi nu, lille du?")
        print(" # Oversigt over konto/grunde/huse, O")
        print(" # Oversigt over alle grunde og grupper, A")
        print(" # Terningslag, T")
        if self.antalGrupper > 0:
            print(" # Bygge huse, H")
        if self.totalAntalGrunde > 0:
            print(" # Bytte grunde, G")
        if self.antalGrundePantsat >0:
            print(" # Afpantsætte grunde, B")
        if self.totalAntalGrunde > 0 and self.totalAntalGrunde > self.antalGrundePantsat:
            print(" # Pantsætte grunde, P")
        return input("Foretag dit valg: ")
