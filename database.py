import pymongo
from config import CONFIG
from spilleplade import SpillePlade

print(CONFIG['MONGO_DATABASE_URI'])
db_client = pymongo.MongoClient(CONFIG['MONGO_DATABASE_URI'])

print("")
dblist = db_client.list_database_names()
print(dblist)
if "Matador" in dblist:
    print("The Matador database exists.")

print("")
db = db_client[CONFIG['M_DATABASE']]
collist = db.list_collection_names()
if "mgames" in collist:
    print("The mgames collection exists.")
print(db.list_collection_names())

print("")
user_collection = db[CONFIG['USER_COLLECTION']]
game_collection = db[CONFIG['GAME_COLLECTION']]
blueprint_collection = db[CONFIG['BLUEPRINT_COLLECTION']]
games = []
for x in game_collection.find():
    games.append({"name": x["name"]})
print(games)
for x in game_collection.find({ "name": "MyGame" },{ }):
    game = x

fields = game["fields"]
players = game["players"]

spilleplade1 = SpillePlade(fields, players)
