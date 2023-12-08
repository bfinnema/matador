from spiller import Spiller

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
        else:
            if i == 2:
                print("Du ejer nu to i gruppe %s" %self.navn)
                self.ejerTo = True
                self.ejerAfTo = sp
                if len(self.deltagere) == 3 and self.alleSolgt:
                    self.ejerAfEn = andenEjer
                    print("andenEjer: %s ejer en grund i gruppe %s. ejerAfEn: %s" %(andenEjer.navn, self.navn, self.ejerAfEn.navn))
            print("%s ejer nu %s grunde i gruppe %s." %(sp.navn, i, self.nummer))
        pass

    def bygHuse(self, sp):
        maxAntalKoeb = len(self.deltagere) * 5 - self.antalHuse()
        if self.pantsatte():
            print("Der er pantsatte grunde i %s. Du kan ikke bygge huse før de er afpantsat." %self.navn)
        elif maxAntalKoeb < 1:
            print("Du kan ikke købe flere hust til %s." %self.navn)
        else:
            antalKoeb = 1000
            while antalKoeb == 1000:
                try:
                    a = input("Hvor mange huse vil du købe? (Max %s). Tast 0, hvis du har fortrudt. " %(maxAntalKoeb))
                    if 0<=int(a)<maxAntalKoeb+1:
                        antalKoeb = int(a)
                        if antalKoeb * self.deltagere[0].husPris > sp.konto:
                            print("Du har ikke råd til %s huse. Vælg et mindre antal." %antalKoeb)
                            antalKoeb = 1000
                    else:
                        print("Tallet skal være større end 0 og højst %s, prøv igen.." %(maxAntalKoeb))
                except ValueError:
                    print("Du skal indtaste et tal!!")
            if antalKoeb > 0:
                deltager1 = self.deltagere[0]
                i=0
                for deltager in self.deltagere:
                    if deltager.antalHuse < deltager1.antalHuse:
                        deltager1 = deltager
                        i += 1
                    elif deltager.antalHuse == deltager1.antalHuse and deltager.pris > deltager1.pris:
                        deltager1 = deltager
                        i += 1
                print("Første hus bygges på %s" %deltager1.navn)
                for _ in range(antalKoeb):
                    self.deltagere[i].bygHus(sp)
                    i = (i+1)%len(self.deltagere)
                print("Din konto er nu på %s kr." %sp.konto)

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
