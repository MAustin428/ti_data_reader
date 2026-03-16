# display/fleets.py

def print_player_fleets(session):
	player_fleets = {
		key: fleet for key, fleet in session.fleets.items()
		if fleet.faction_key == session.player_faction.key
	}

	if not player_fleets:
		print("\nNo fleets found.")
		input("\npress Enter to continue...")
		return

	from display.cli import Menu
	fleet_options = {
        i: (fleet.display_name, lambda s, k=key: show_fleet_detail(s, k))
        for i, (key, fleet) in enumerate(player_fleets.items())
	}
	Menu(session, fleet_options).run()

def show_fleet_detail(session, fleet_key):
	f = session.fleets[fleet_key]
	print(f"\n{f.display_name}")
    print(f"  Ships: {len(f.ship_keys)}")
    input("\nPress Enter to continue")