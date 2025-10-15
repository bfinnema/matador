import math

class ProevLykken(object):

    def __init__(self, tekst, farve, plType, beloeb, felt, antalFelterBagud):
        self.tekst = tekst
        self.farve = farve
        self.plType = plType
        self.beloeb = beloeb
        self.felt = felt
        self.antalFelterBagud = antalFelterBagud
        pass

    def eksekver(self, sp, banken):
        skyldigBeloeb = 0
        print("Prøv Lykken kort: %s" %self.tekst)
        pltekst = self.tekst + "\n\n"
        sp.prøvLykkenType = self.plType
        if self.plType == 1:
            # Type 1: Får penge eller skal betale.
            if self.beloeb > 0:
                banken.betal(sp, self.beloeb)
                t = "Der blev indsat %s kr på din konto, som nu er på %s" %(self.beloeb, sp.konto)
                print(t)
                sp.beskedTilSpiller(t)
                pltekst += t
            else:
                skyldigBeloeb = -self.beloeb
                t = "Du skal betale %s." %(skyldigBeloeb)
                sp.beskedTilSpiller(t)
                print(t)
                pltekst += t
        elif self.plType == 2:
            # Type 7: Del ud til de andre.
            sp.TilAlleDeAndre = True
            sp.beskedTilSpiller("Du skal betale til de andre spillere.")
        elif self.plType == 3:
            # Type 3: Skal betale per hus.
            if sp.totalAntalHuse > 0:
                ejendomsskat = sp.totalAntalHuse * self.beloeb
                skyldigBeloeb = -ejendomsskat
                t = "Du skal betale %s kr i ejendomsskat." %(skyldigBeloeb)
                print(t)
                sp.beskedTilSpiller(t)
                pltekst += t
            else:
                t = "Du har ingen huse og skal ikke betale."
                print(t)
                sp.beskedTilSpiller(t)
                pltekst += t
        elif self.plType == 4:
            # Type 4: Rykke til nærmeste Rederi og betal ejeren 2 gange.
            # variablen felt angiver antal felter på brættet (f.eks. 40)
            sp.tilFelt = (math.floor((sp.feltnr+5)/10)*10+5)%self.felt
            sp.faarStartPenge = True
            sp.proevLykkenRyk = 1
            t = "Du skal rykke til rederiet på felt nummer %s." %(sp.tilFelt+1)
            print(t)
            sp.beskedTilSpiller(t)
            pltekst += t
        elif self.plType == 5:
            # Type 5: Ryk til felt. Får ikke start penge.
            # variablen felt angiver det felt, spilleren skal rykke til
            sp.tilFelt = self.felt
            t = "%s skal i fængsel, felt nummer %s." %(sp.navn, sp.tilFelt)
            print(t)
            sp.beskedTilSpiller(t)
            sp.faarStartPenge = False
            sp.proevLykkenRyk = 1
            sp.faengslet = True
        elif self.plType == 6:
            # Type 6: Ryk til felt. Får start penge.
            # variablen felt angiver det felt, spilleren skal rykke til
            sp.tilFelt = self.felt
            t = "%s skal til felt nummer %s" %(sp.navn, sp.tilFelt)
            print(t)
            sp.beskedTilSpiller(t)
            pltekst += t
            sp.faarStartPenge = True
            sp.proevLykkenRyk = 1
        elif self.plType == 7:
            # Type 7: Modtag af hver medspiller.
            sp.modtagFraDeAndre = True
        elif self.plType == 8:
            # Type 8: Benådning.
            sp.antalBenaadningsKort = sp.antalBenaadningsKort + 1
            t = "Du fik et benådningskort, som kan bruges senere."
            print(t)
            sp.beskedTilSpiller(t)
        elif self.plType == 9:
            # Type 9: Ryk x felter tilbage.
            # variablen felt angiver antal felter på brættet (f.eks. 40)
            sp.proevLykkenRyk = -1
            sp.faarStartPenge = False
            if (sp.feltnr - self.antalFelterBagud >= 0):
                sp.tilFelt = sp.feltnr - self.antalFelterBagud
            else:
                sp.tilFelt = sp.feltnr - self.antalFelterBagud + self.felt
            t = "Du skal rykke tilbage til felt %s." %sp.tilFelt
            print(t)
            sp.beskedTilSpiller(t)
            pltekst += t
        # self.prøvLykkenVindue(pltekst)
        return skyldigBeloeb

    def laesTekst(self):
        return self.tekst

    """ def prøvLykkenVindue(self, tekst):
        def lukVindue():
            answer_window.destroy()
            pass
        answer_window = tk.Tk()
        answer_window.title("Prøv Lykken Kort")
        txt_pl = tk.Text(master=answer_window)
        txt_pl.pack()
        txt_pl.insert("1.0",tekst)
        btn_ok = Button(master=answer_window, width=200, bg="blue", fg="white", text="Ja", command=lukVindue)
        btn_ok.pack(padx=2, pady=2)
        answer_window.mainloop()
        pass """

# Type 1: Får penge eller skal betale.
# Type 3: Skal betale per hus.
# Type 4: Rykke til nærmeste Rederi og betal ejeren 2 gange.
# Type 5: Ryk til felt. Får ikke start penge.
# Type 6: Ryk til felt. Får start penge.
# Type 7: Modtag af hver medspiller.
# Type 8: Benådning.
# Type 9: Ryk x felter tilbage.
