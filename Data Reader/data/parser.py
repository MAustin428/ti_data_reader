# data/parser.py
from models.faction import Faction
from models.councilor import Councilor
from models.fleet import Fleet
from models.org import Org

def get_gamestate(gamedata, name):
	return gamedata["gamestates"][f"PavonisInteractive.TerraInvicta.{name}"]

def parse_factions(gamedata):
	factions = {}
	for entry in get_gamestate(gamedata, "TIFactionState"):
		key = entry["Key"]["value"]
		v = entry["Value"]
		factions[key] = Faction(
			key=key,
			name = v["displayName"],
			resources=v["resources"],
			hate={h["Key"]["value"]: h["Value"] for h in v["factionHate"]},
			councilor_keys=[c["value"] for c in v["councilors"]],
			fleet_keys=[f["value"] for f in v["fleets"]],
		)
	return factions

def parse_councilors(gamedata):
	councilors = {}
	for entry in get_gamestate(gamedata, "TICouncilorState"):
        key = entry["Key"]["value"]
        v = entry["Value"]
        if v["faction"] is None:
        	continue
        councilors[key] = Councilor(
        	key=key,
        	first_name=v["personalName"],
        	last_name=v["familyName"],
        	faction_key=v["faction"]["value"],
        	attributes=v["attributes"],
        	traits=v["traitTemplateNames"],
        	xp=v["XP"],
        	status=v["status"],
        	)
    return councilors

def parse_fleets(gamedata):
	fleets = {}
    for entry in get_gamestate(gamedata, "TISpaceFleetState"):
        key = entry["Key"]["value"]
        v = entry["Value"]
        fleets[key] = Fleet(
        	key=key,
        	faction_key=v["faction"]["value"],
        	ship_keys=[s["value"] for s in v["ships"]],
        	display_name=v["displayName"],
    	)
    return fleets

def parse_orgs(gamedata):
	orgs = {}
    for entry in get_gamestate(gamedata, "TIOrgState"):
        key = entry["Key"]["value"]
        v = entry["Value"]
        orgs[key] = Org(
            key=key,
            name=v["displayName"],
            faction_key=v["factionOrbit"]["value"] if v["factionOrbit"] else None,
            councilor_key=v["assignedCouncilor"]["value"] if v["assignedCouncilor"] else None,
            tier=v["tier"],
            income={
                "Money": v["incomeMoney_month"],
                "Influence": v["incomeInfluence_month"],
                "Operations": v["incomeOps_month"],
                "Boost": v["incomeBoost_month"],
                "MissionControl": v["incomeMissionControl"],
                "Research": v["incomeResearch_month"],
            },
            # home region, country
        )
    return orgs
