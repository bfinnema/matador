import pymongo
from config import CONFIG

class GameDatabase(object):
    
    def __init__(self) -> None:
        self.db_client = pymongo.MongoClient(CONFIG['MONGO_DATABASE_URI'])
        self.db = self.db_client[CONFIG['M_DATABASE']]
        self.user_collection = self.db[CONFIG['USER_COLLECTION']]
        self.game_collection = self.db[CONFIG['GAME_COLLECTION']]
        self.blueprint_collection = self.db[CONFIG['BLUEPRINT_COLLECTION']]
        pass

    def getGameCollection(self):
        games = []
        for game in self.game_collection.find():
            games.append({"name": game["name"]})
        # print(games)
        return games
    
    def getGame(self, name):
        # print(f"In getGame. name is {name}")
        for x in self.game_collection.find({ "name": name },{ }):
            game = x
        return game

    def savePlayersStatus(self, game_name, players):
        myquery = { "name": game_name }
        newvalues = { "$set": { "players": players } }
        self.game_collection.update_one(myquery, newvalues)
        print(f"Synced the players of game {game_name} to the DB")
        pass

    def saveOnePlayerStatus(self, game_name, player):
        pass

    def saveFieldsStatus(self, game_name, fields):
        myquery = { "name": game_name }
        newvalues = { "$set": { "fields": fields } }
        self.game_collection.update_one(myquery, newvalues)
        print("Synced the fields to the DB")
        pass

    def saveGroupsStatus(self, game_name, groups):
        myquery = { "name": game_name }
        newvalues = { "$set": { "groups": groups } }
        self.game_collection.update_one(myquery, newvalues)
        print("Synced the groups to the DB")
        pass

    def saveBankStatus(self, game_name, bank):
        myquery = { "name": game_name }
        newvalues = { "$set": { "bank": bank } }
        self.game_collection.update_one(myquery, newvalues)
        print("Synced the bank to the DB")
        pass

    def saveActivePlayer(self, game_name, actPlayerNo):
        myquery = { "name": game_name }
        newvalues = { "$set": { "activePlayer": actPlayerNo } }
        self.game_collection.update_one(myquery, newvalues)
        print("Synced active player number to the DB")
        pass

    def classicBlueprint(self):
        pass

    def newBlueprint(self, name, fields, groups):
        pass

