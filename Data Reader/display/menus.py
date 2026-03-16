# display/menus.py
from display import factions as faction_display
from display import councilors as councilors_display
from display import fleets as fleets_display
from display import orgs as orgs_display

MAIN_MENU = {
	0: ("Player resources", resource_display.print_player_resources),
	1: ("Hate levels targeted at a faction", faction_display.print_faction_hate),
	2: ("Faction councilors", councilors_display.print_player_councilors),
	3: ("Faction fleets", fleets_display.print_player_fleets),
	4: ("Faction orgs", orgs_display.print_player_orgs),
}