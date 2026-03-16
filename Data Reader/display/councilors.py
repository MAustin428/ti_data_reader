# display/councilors.py

def print_faction_councilors(session):
	from display.cli import Menu
	councilor_options = {
		i: (f"{session.councilors[key].first_name} {session.councilors[key].last_name}", lambda s, k=key: show_councilor_details(s, k))
		for i, key in enumerate(session.player_faction.councilor_keys)
	}
	Menu(session.councilor_options).run()


def show_councilor_detail(session, councilor_key):
    c = session.councilors[councilor_key]
    print(f"\n{c.first_name} {c.last_name}")
    print(f"  Status: {c.status}")
    print(f"  XP: {c.xp}")
    print("\n  Attributes:")
    for attr, value in c.attributes.items():
        print(f"    {attr}: {value}")
    print("\n  Traits:")
    for trait in c.traits:
        print(f"    {trait}")
    input("\nPress Enter to continue...")