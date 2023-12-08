from matadorSpil import MatadorSpil
from gamedatabase import GameDatabase
from vælgSpil import VælgSpil

if __name__ == '__main__':

    # With Flask game and user admin:
    # 1. Open window. Ask user to select game or go to website to admin games.
    # 2. When game selected, close window. Fetch game in DB.
    # 3. Integrate games - MatadorSpil and the one from DB. (What happens in case of differences? Make DB master (later))
    # 4. Initialise the game, including gameboard and all

    game_db = GameDatabase()
    games = game_db.getGameCollection()
    print(games)
    spil_valg = VælgSpil()
    valgt_spil = spil_valg.vælgSpil(games)
    print(valgt_spil)
    mitSpil = game_db.getGame(valgt_spil["name"])

    m = MatadorSpil(mitSpil)
    # testMatadorObject()

    print("SPILLET STARTER. %s starter" %m.aktivSpiller.navn)
    print("***********************")
    print("")
    
    while not m.spilletErSlut:
        m.mRound += 1
        m.aktivSpillerMenu()
        terningSum, toEns = m.rafleBaeger.ryst()
        if m.aktivSpiller.faengslet:
            print("***** Du er i fængsel *****")
            m.felter[m.aktivSpiller.feltnr].faengselsRunde(m.aktivSpiller, toEns)
        else:
            restBeloeb = 0
            m.aktivSpiller.tilFelt = (m.aktivSpiller.feltnr + terningSum) % len(m.felter)
            destFelt = m.felter[m.aktivSpiller.tilFelt]
            for _ in range(terningSum):
                m.aktivSpiller.feltnr = (m.aktivSpiller.feltnr + 1) % len(m.felter)
                m.felter[m.aktivSpiller.feltnr].passerer(m.aktivSpiller, m.banken)
            print("Du rykker til felt nummer %s, %s" %(m.aktivSpiller.tilFelt+1, destFelt.navn))
            kreditorType, skyldigBeloeb, auktion, landetStatus = destFelt.landet(m.aktivSpiller, terningSum, m.banken)

            if destFelt.LaesFeltType() == "Lykken":
                skyldigBeloeb = m.checkProevLykken(destFelt)

            while m.aktivSpiller.proevLykkenRyk < 0 or m.aktivSpiller.proevLykkenRyk > 0:
                destFelt = m.felter[m.aktivSpiller.tilFelt]
                while m.aktivSpiller.feltnr != m.aktivSpiller.tilFelt:
                    m.aktivSpiller.feltnr = (m.aktivSpiller.feltnr + m.aktivSpiller.proevLykkenRyk) % len(m.felter) # proevLykkenRyk kan være 1 eller -1, afhængig af, om spilleren skal rykke frem eller tilbage.
                    m.felter[m.aktivSpiller.feltnr].passerer(m.aktivSpiller, m.banken)
                kreditorType, skyldigBeloeb, auktion, landetStatus = m.felter[m.aktivSpiller.feltnr].landet(m.aktivSpiller, terningSum, m.banken)
                m.aktivSpiller.proevLykkenRyk = 0
                if m.felter[m.aktivSpiller.tilFelt].LaesFeltType() == "Lykken":
                    skyldigBeloeb = m.checkProevLykken(m.felter[m.aktivSpiller.tilFelt])

            if auktion:
                m.auktion(destFelt)

            if skyldigBeloeb > 0:
                restBeloeb = skyldigBeloeb - m.aktivSpiller.konto
                if m.aktivSpiller.konto < skyldigBeloeb:
                    print("Du har ikke nok på din konto til at betale det skyldige beløb.")
                    restBeloeb = m.skafPenge(m.aktivSpiller, restBeloeb)
                if restBeloeb > 0:
                    print("Du kunne ikke rejse penge nok til at betale det skyldige beløb, og er derfor gået fallit og udgår af spillet.")
                    m.terminerSpiller(m.aktivSpiller)
                else:
                    if kreditorType in ("Gade", "Bryggeri", "Rederi"):
                        m.aktivSpiller.betal(destFelt.ejer, skyldigBeloeb)
                    else:
                        m.aktivSpiller.betal(m.banken, skyldigBeloeb)
                        # m.aktivSpiller.transaktion(-skyldigBeloeb)
                    print("Din konto efter betaling af det skyldige beløb: %s." %(m.aktivSpiller.konto))

        # Find spiller til næste runde
        if toEns and not m.aktivSpiller.erLigeKommetUd:
            print("Du slog to ens, så det er din tur igen")
            # KUN TRE GANGE - Programmer det!!!
        else:
            # print("Slog ikke to ens. Aktiv Spiller nummer %s." %aktivSpNo)
            m.aktivSpiller.erLigeKommetUd = False
            m.aktivSpillerNo = (m.aktivSpillerNo + 1) % m.antalSpillere
            m.aktivSpiller = m.spillere[m.aktivSpillerNo]
            while m.aktivSpiller.bankerot:
                m.aktivSpillerNo = (m.aktivSpillerNo + 1) % m.antalSpillere
                # print("Aktiv Spiller nummer %s." %aktivSpNo)
                # print("Aktiv spiller navn: %s" %m.spillere[aktivSpNo].navn)
                m.aktivSpiller = m.spillere[m.aktivSpillerNo]
        print("")
        print("")
        print("***********************")
        print("Det er %s's tur" %m.aktivSpiller.navn)

    print("")
    print("")
    print("***********************")
    print("Spillet er slut!")

    # Make the gameboard an object to be imported
    # Make DB game the master
    # Select prøvlykken stak