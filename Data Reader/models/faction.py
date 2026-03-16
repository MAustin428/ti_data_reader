# models/faction.py

from dataclasses import dataclass

@dataclass
class Faction:
	key: int
	name: str
	resources: dict
	hate: dict # {faction_key: float}
	councilor_keys: list
	fleet_keys: list