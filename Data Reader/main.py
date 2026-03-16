# Entry point, menu loop

from data.loader import open_file
from models.session import GameSession
from display.cli import MainMenu

gamedata = load_save()
session = GameSession(gamedata)
MainMenu(session).run()