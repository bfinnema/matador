import tkinter as tk
# from functools import partial
from tkmacosx import Button
from felter.felt import Felt
from spiller import Spiller
from gruppe import Gruppe

class Grund(Felt):

    def __init__(self, navn, farve, fontFarve, feltType, pris, leje, ejer, gruppe):
        super().__init__(navn, farve, fontFarve, feltType)
        self.pris = pris
        self.returPris = pris*90/100
        self.leje = leje
        self.ejer = ejer
        self.gruppe = gruppe
        self.pantsat = False
        self.pantsaetningsVaerdi = pris/2
        pass

    def landet(self, sp, terningSum, banken):
        betaling = 0
        auktion = False
        print("%s er landet på %s, type %s." %(sp.navn, self.navn, self.feltType))
        sp.beskedTilSpiller("%s er landet på %s, type %s." %(sp.navn, self.navn, self.feltType))
        if sp.harPasseretStart:
            if self.ejer.navn == "Banken":
                if sp.konto > self.pris:
                    print("Denne grund ejes af %s. Du kan købe den for %s" %(self.ejer.navn, self.pris))
                    sp.beskedTilSpiller("Denne grund ejes af %s. Du kan købe den for %s" %(self.ejer.navn, self.pris))
                    if self.vilDuKøbe("Denne grund ejes af %s. Du kan købe den for %s" %(self.ejer.navn, self.pris)):
                        self.aendreEjer(sp)
                        self.gruppe.opdaterGruppe(sp)
                        sp.koebGrund(self, banken)
                    else:
                        auktion = True
                else:
                    print("Denne grund ejes af %s, men du har ikke råd til at købe den. Ha ha. Den sendes til auktion." %self.ejer.navn)
                    sp.beskedTilSpiller("Denne grund ejes af %s, men du har ikke råd til at købe den. Ha ha. Den sendes til auktion." %self.ejer.navn)
                    auktion = True
            elif self.ejer == sp:
                print("Du ejer allerede denne grund")
                sp.beskedTilSpiller("Du ejer allerede denne grund")
            else:
                betaling = self.beregnLeje(self.ejer, terningSum)
                print("Denne grund ejes af %s. Du skal betale leje, %s kr." %(self.ejer.navn, betaling))
                sp.beskedTilSpiller("Denne grund ejes af %s. Du skal betale leje, %s kr." %(self.ejer.navn, betaling))
        else:
            print("Du har ikke passeret Start første gang, og kan derfor ikke købe grunde endnu.")
            sp.beskedTilSpiller("Du har ikke passeret Start første gang, og kan derfor ikke købe grunde endnu.")
        return self.LaesFeltType(), betaling, auktion

    def vilDuKøbe(self, tekst):
        def svarJa():
            svar = True
            answer_window.destroy()
            pass
        def svarNej():
            svar = False
            answer_window.destroy()
            pass
        svar = True
        answer_window = tk.Tk()
        answer_window.title("Svar venligst")
        txt_question = tk.Text(master=answer_window)
        txt_question.pack()
        txt_question.insert("1.0",tekst)
        btn_ja = Button(master=answer_window, width=200, bg="blue", fg="white", text="Ja", command=svarJa)
        btn_ja.pack(padx=2, pady=2)
        btn_nej = Button(master=answer_window, width=200, bg="blue", fg="white", text="Nej", command=svarNej)
        btn_nej.pack(padx=2, pady=2)
        answer_window.mainloop()
        return svar

    def beregnLeje(self, sp, slag):
        return 0

    def aendreEjer(self, ejer):
        self.ejer = ejer
        print("Ejer af %s er nu %s" %(self.navn, self.ejer.navn))
        pass
