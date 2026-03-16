# models/org.py
from dataclasses import dataclass

@dataclass
class Org:
	key: int
	name: str
	faction_key: int
	councilor_key: int
	tier: int
	income: dict
	# stats?
	# missions?
