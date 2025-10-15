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

    print("***********************")
    print("Spillet er slut")
    
    # Make the gameboard an object to be imported
    # Make DB game the master
    # Select prøvlykken stak
    # https://trinket.io/docs/colors