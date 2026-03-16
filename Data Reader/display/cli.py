# display/cli.py

class Menu:
	def __init__(self, session, options):
		self.session = session
		self.options = options # dict of {int: (label, callable)}

	def show(self):
		for key, (label, _) in self.options.items():
			print(f"{key}: {label}")
		print ("q: Quit")

	def run(self):
		while True:
			self.show()
			choice = input("> ").strip()
			if choice == 'q':
				return
			try:
				key = int(choice)
				if key in self.options:
					self.options[key][1](self.session)
				else:
					print(f"{choice} is not a valid option.")
			except ValueError:
				print("Please enter a number or 'q'.")

class MainMenu(Menu):
	def __init__(self, session):
		from display.menus import MAIN_MENU
		super().__init__(session, MAIN_MENU)