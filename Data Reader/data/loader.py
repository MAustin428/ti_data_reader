# File I/O (open_file, set_path)

from pathlib import Path
import json

DEFAULT_SAVE_PATH = '/home/cassandra/.steam/root/steamapps/compatdata/1176470/pfx/drive_c/users/steamuser/My Documents/My Games/TerraInvicta/Saves'
AUTOSAVE_FILENAME = 'Autosave.json'

def load_save(default_path=DEFAULT_SAVE_PATH):
	print('Enter filename or leave blank for most recent autosave:')
	filename = input("> ").strip()
	if filename == '':
		filename = AUTOSAVE_FILENAME

	full_path = Path(default_path) / filename
	print(f"Loading {full_path}...")

	with open(full_path) as f:
		return json.load(f)