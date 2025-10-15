class Gruppe(object):

    def __init__(self, ejer):
        self.navn = "none"
        self.nummer = 0
        self.deltagere = []
        self.gruppeType = "none"
        self.ejer = ejer
        self.ejerTo = False
        self.ejerAfTo = ejer
        self.ejerAfEn = ejer
        self.alleSolgt = False
        pass

    def opdaterGruppe(self, sp):
        i = 0
        self.alleSolgt = True
        for deltager in self.deltagere:
            if deltager.ejer == sp:
                i = i + 1
            elif deltager.ejer.navn == "Banken":
                self.alleSolgt = False
                print("Ikke alle i %s er solgt endnu" %self.navn)
            else:
                andenEjer = deltager.ejer
                print("andenEjer: %s ejer %s i gruppe %s. deltager.ejer: %s" %(andenEjer.navn, deltager.navn, self.navn, deltager.ejer.navn))
        if i == len(self.deltagere):
            self.ejer = sp
            sp.antalGrupper += 1
            print("%s ejer nu hele gruppe %s" %(sp.navn, self.nummer))
            self.ejerTo = False
            self.ejerAfEn = sp
            self.ejerAfTo = sp
        elif i == 2:
            print("Du ejer nu to i gruppe %s" %self.navn)
            self.ejerTo = True
            self.ejerAfTo = sp
            if len(self.deltagere) == 3 and self.alleSolgt:
                self.ejerAfEn = andenEjer
                print("andenEjer: %s ejer en grund i gruppe %s. ejerAfEn: %s" %(andenEjer.navn, self.navn, self.ejerAfEn.navn))
            print("%s ejer nu %s grunde i gruppe %s." %(sp.navn, i, self.nummer))
        elif i == 1:
            print("Du ejer nu en i gruppe %s" %self.navn)
            if len(self.deltagere) == 2 and self.alleSolgt:
                self.ejerTo = True
                self.ejerAfEn = sp
            print("%s ejer nu %s grunde i gruppe %s." %(sp.navn, i, self.nummer))
        else:
            print(f"Du ejer jo ikke nogen i gruppe {self.nummer}. Mærkeligt!")
        pass

    def bygHuse(self, sp, antalKoeb, banken):
        def findGrund():
            g = 0
            færrestHuse = self.deltagere[0]
            dyresteGrund = self.deltagere[0]
            færrestHuseNo = 0
            dyresteGrundNo = 0
            refPris = self.deltagere[0].pris
            refAntalHuse = self.deltagere[0].antalHuse
            i = 0
            for deltager in self.deltagere:
                if deltager.pris > refPris:
                    refPris = deltager.pris
                    dyresteGrund = deltager
                    dyresteGrundNo = i
                if deltager.antalHuse < refAntalHuse:
                    refAntalHuse = deltager.antalHuse
                    færrestHuse = deltager
                    færrestHuseNo = i
                i += 1
            if færrestHuse.antalHuse == dyresteGrund.antalHuse:
                g = dyresteGrundNo
            else:
                g = færrestHuseNo
            return g
        for _ in range(antalKoeb):
            grundNo = findGrund()
            self.deltagere[grundNo].bygHus(sp, banken)
            print(f"Der bygges hus på {self.deltagere[grundNo].navn}. Nu er der {self.deltagere[grundNo].antalHuse} på den grund")
        print("Din konto er nu på %s kr." %sp.konto)
        pass

    def sælgHuse(self, sp, antalSalg, banken):
        def findGrund():
            g = 0
            flestHuse = self.deltagere[0]
            dyresteGrund = self.deltagere[0]
            flestHuseNo = 0
            dyresteGrundNo = 0
            refPris = self.deltagere[0].pris
            refAntalHuse = self.deltagere[0].antalHuse
            i = 0
            for deltager in self.deltagere:
                if deltager.pris > refPris:
                    refPris = deltager.pris
                    dyresteGrund = deltager
                    dyresteGrundNo = i
                if deltager.antalHuse > refAntalHuse:
                    refAntalHuse = deltager.antalHuse
                    flestHuse = deltager
                    flestHuseNo = i
                i += 1
            if flestHuse.antalHuse >= dyresteGrund.antalHuse:
                g = flestHuseNo
            else:
                g = dyresteGrundNo
            return g
        for _ in range(antalSalg):
            grundNo = findGrund()
            self.deltagere[grundNo].saelgHus(sp, banken)
            print(f"Der sælges hus fra {self.deltagere[grundNo].navn}. Nu er der {self.deltagere[grundNo].antalHuse} på den grund")
        print("Din konto er nu på %s kr." %sp.konto)
        pass

    def antalHuse(self):
        ah = 0
        for deltager in self.deltagere:
            ah += deltager.antalHuse
        return ah

    def pantsatte(self):
        ps = False
        for deltager in self.deltagere:
            if deltager.pantsat:
                ps = True
        return ps
    
    def saelgHuse(self, sp, beloeb):
        i = 0
        antalHuse = self.antalHuse()
        print("Der er %s huse at sælge i %s." %(antalHuse, self.navn))
        while beloeb > 0 and antalHuse > 0:
            print("Undersøger, om der er huse at sælge på %s" %self.deltagere[i].navn)
            if self.deltagere[i].antalHuse > 0:
                self.deltagere[i].saelgHus(sp)
                beloeb -= self.deltagere[i].husPris/2
                antalHuse -= 1
            i = (i+1)%len(self.deltagere)
        return beloeb

    def LaesGruppeType(self):
        return self.gruppeType
