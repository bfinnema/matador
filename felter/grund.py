from felter.felt import Felt

class Grund(Felt):

    def __init__(self, navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe):
        super().__init__(navn, farve, fontFarve, feltType)
        self.pris = pris
        self.returPris = int(pris*90/100)
        self.købsPris = 0
        self.leje = leje
        self.ejer = ejer
        self.gruppe = gruppe
        self.pantsat = False
        self.pantsaetningsVaerdi = int(pris/2)
        pass

    def landet(self, sp, terningSum, banken):
        betaling = 0
        landetStatus = 0  
            # 0=Ikke mulighed for at købe grund, 
            # 1=Mulighed for at købe grund og har råd, 
            # 2=Mulighed for at købe grund og har ikke råd -> auktion, 
            # 3=Mulighed for at købe grund men vil ikke -> auktion
            # 4=Skal betale leje
            # 5=Skal i fængsel
        # print("%s er landet på %s, type %s." %(sp.navn, self.navn, self.feltType))
        if sp.harPasseretStart:
            if self.ejer == banken:
                if sp.konto > self.pris:
                    t = "%s ejes af %s. Du kan købe den for %s kr." %(self.navn, self.ejer.navn, self.pris)
                    landetStatus = 1
                else:
                    t = "%s ejes af %s, men du har ikke råd til at købe den. Ha ha. Den sendes til auktion." %(self.navn, self.ejer.navn)
                    landetStatus = 2
            elif self.ejer == sp:
                t = f"Du ejer allerede {self.navn}"
            else:
                betaling = self.beregnLeje(self.ejer, terningSum)
                if self.pantsat:
                    t = f"{self.navn} ejes af {self.ejer.navn}. Den er pantsat, så du skal ikke betale leje."
                else:
                    t = "%s ejes af %s. Du skal betale leje, %s kr." %(self.navn, self.ejer.navn, betaling)
                landetStatus = 4
        else:
            t = "Du har ikke passeret Start første gang, og kan derfor ikke købe grunde endnu."
        print(t)
        sp.beskedTilSpiller(t)
        return self.ejer, betaling, landetStatus

    def beregnLeje(self, sp, slag):
        return 0

    def aendreEjer(self, ejer):
        self.ejer = ejer
        print("Ejer af %s er nu %s" %(self.navn, self.ejer.navn))
        pass
