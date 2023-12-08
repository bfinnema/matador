import os

CONFIG = {
    "SECRET_KEY": os.environ.get('SECRET_KEY') or 'you-will-never-guess',
    "MONGO_DATABASE_URI": os.environ.get('DATABASE_URL') or 'mongodb://localhost:27017/',
    "M_DATABASE": "Matador",
    "USER_COLLECTION": "users",
    "GAME_COLLECTION": "mgames",
    "BLUEPRINT_COLLECTION": "blueprints"
}