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

    def savePlayerStatus(self, player):
        pass

    def saveFieldStatus(self, field):
        pass

    def saveGroupStatus(self, group):
        pass

    def classicBlueprint(self):
        pass

    def newBlueprint(self, name, fields, groups):
        pass

