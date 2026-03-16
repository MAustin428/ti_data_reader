# display/orgs.py

def print_player_orgs(session):
    player_orgs = {
        key: org for key, org in session.orgs.items()
        if org.faction_key == session.player_faction.key
    }

    if not player_orgs:
        print("\nNo orgs found.")
        input("\nPress Enter to continue...")
        return

    from display.cli import Menu
    org_options = {
        i: (org.name, lambda s, k=key: show_org_detail(s, k))
        for i, (key, org) in enumerate(player_orgs.items())
    }
    Menu(session, org_options).run()

def show_org_detail(session, org_key):
	o = session.orgs[org_key]
	print(f"\n{o.name}")
    print(f"  Tier: {o.tier}")
    if o.councilor_key and o.councilor_key in session.councilors:
    	c = session.councilors[o.councilor_key]
    	print(f"  Assigned to: {c.first_name} {c.last_name}")
    else:
        print(f"  Assigned to: Unassigned")
    print("\n  Monthly Income:")
    for resource, amount in o.income.items():
    	if amount > 0:
            print(f"    {resource}: {amount}")
    input("\nPress Enter to continue...")