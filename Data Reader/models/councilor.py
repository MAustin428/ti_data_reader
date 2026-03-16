# models/councilor.py
from dataclasses import dataclass

@dataclass
class Councilor:
	key: int
	first_name: str
	last_name: str
	faction_key: int
	attributes: dict
	traits: list
	xp: int
	status: str
