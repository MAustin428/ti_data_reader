# display/factions.py

RESOURCE_PRINT_ORDER = [
    'Money', 'Influence', 'Operations', 'Boost', 'MissionControl',
    'Projects', 'Research', 'Water', 'Volatiles', 'Metals',
    'NobleMetals',  'Fissiles', 'Exotics', 'Antimatter'
]

def print_player_resources(session):
	resources = session.player_faction.resources
	print(f"\n{session.player_faction.name} resources:")
	for name in RESOURCE_PRINT_ORDER:
		if name in resources:
			print(f"  {name}: {resources[name]}")
	input("\nPress Enter to continue...")

def print_faction_hate(session):
	from display.cli import Menu
	faction_options = {
		i: (session.faction_names[key], lambda s, k=key: show_hate_for_faction(s, k))
		for i, key in enumerate(session.faction_keys)
	}
	Menu(session, faction_options).run()

def show_hate_for_faction(session, faction_key):
	faction = serssion.factions[faction_key]
	print(f"\nHate for {faction.name}:")
	for hating_key, hate_value in faction.hate.items():
		hating_name = session.factions[hating_key].name
		print(f" {session.faction_names[hating_key]}: {hate_value}")
	input("\nPress Enter to continue")