# session.py
from data.parser import parse_factions, parse_councilors, parse_fleets, parse_orgs

class Gamesession:
    def __init__(self, gamedata):
        self.factions = parser.parse_factions(gamedata) # {key: Faction}
        self.councilors = parser.parse_councilors(gamedata) # key: Councilor}
        self.fleets = parser.parse_fleets(gamedata)
        self.orgs = parser.parse_orgs(gamedata)
        self.player_faction = self._find_player_faction(gamedata)

def _find_player_faction(self, gamedata):
    ps = gamedaata["gamestates"]["PavonisInteractive.TerraInvicta.TIPlayerState"]
    for entry in ps:
        if entry["Value"]["isAI"] is False:
            faction_key = entry["Value"]["faction"]["value"]
            return self.factions[faction_key]
    raise Exception("Could not find a non-AI player")