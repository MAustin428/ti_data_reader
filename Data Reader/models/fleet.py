# models/fleet.py
from dataclasses import dataclass

@dataclass
class Fleet:
	key: int
	faction_key: int
	ship_keys: list
	display_name: str
	# mission?
	# current location?
	# eta at destination?