import os
import datetime
import time
import json
import colorama
from colorama import Fore, Back, Style

colorama.init()

save_file_path = os.path.expandvars(r"%APPDATA%\Godot\app_userdata\Cruelty Squad\savegame.save") # Default save file path
stocks_file_path = os.path.expandvars(r"%APPDATA%\Godot\app_userdata\Cruelty Squad\stocks.save") # Default stocks file path

# Ordered to match Cruelty Squad's internal weapons_unlocked array indices (0-28)
WEAPONS = [
    "Parasonic D2 Silenced Pistol",
    "K&H R5",
    "SNOOZEFEST Animal Control Pistol",
    "Expandable Baton",
    "Balotelli Hypernova",
    "Security Systems Anti-Armor Device",
    "Stern AWS 3000",
    "K&H X20",
    "Minato M9",
    "New Safety M62",
    "Riot Pacifier",
    "AMG4",
    "Precise Industries AS15",
    "Mowzer SP99",
    "Security Systems Cerebral Bore",
    "Spectacular Dynamics MCR Carbine",
    "Bolt ACR",
    "Flashlight",
    "Zippy 3000",
    "BN-99",
    "BAG-82",
    "Stern M17",
    "Parasonic C3 DNA Scrambler",
    "Fiberglass Fishing Rod",
    "RPO-80 Sanitization System",
    "ZKZ Transactional Rifle",
    "Parasonic MP-1 Nailer",
    "Raymond Shocktroop Tactical",
    "Abscess Ironworks Lux ff374f727ce9d6d6e93be0793733c321",
]

STARTER_WEAPON_COUNT = 4

IMPLANT_SLOTS = ("Head", "Torso", "Arms", "Legs", "Special")

# Exact implant names from Cruelty Squad's Implants.gd grouped by equipment slot
IMPLANTS = [
    # Head
    ("Composite Helmet", "Head"),
    ("Zoom N Go Bionic Eyes", "Head"),
    ("Life Sensor", "Head"),
    ("Skullgun", "Head"),
    ("Goo Overdrive", "Head"),
    ("Flowerchute", "Head"),
    ("Cortical Scaledown+", "Head"),
    ("Tattered Rain Hat", "Head"),
    ("Eyes of Corporate Insight", "Head"),
    ("Nightmare Vision Goggles", "Head"),
    ("Night Vision Goggles", "Head"),
    ("Holy Scope", "Head"),
    # Torso
    ("CSIJ Level II Body Armor", "Torso"),
    ("CSIJ Level IIB Body Armor", "Torso"),
    ("CSIJ Level III Body Armor", "Torso"),
    ("CSIJ Level IV Body Armor", "Torso"),
    ("CSIJ Level V Biosuit", "Torso"),
    ("CSIJ Level VI Golem Exosystem", "Torso"),
    ("Tactical Blast Shield", "Torso"),
    ("Load Bearing Vest", "Torso"),
    ("Hazmat Suit", "Torso"),
    ("Military Camouflage", "Torso"),
    ("Stealth Suit", "Torso"),
    ("Bouncy Suit", "Torso"),
    ("Extravagant Suit", "Torso"),
    ("Biothruster", "Torso"),
    ("Biojet", "Torso"),
    # Arms
    ("HE Grenade", "Arms"),
    ("Flechette Grenade", "Arms"),
    ("ZZzzz Special Sedative Grenade", "Arms"),
    ("First Aid Kit", "Arms"),
    ("Zomy X-200 Portable Cassette Player", "Arms"),
    ("Augmented arms", "Arms"),
    ("Abominator", "Arms"),
    ("Grappendix", "Arms"),
    ("Angular Advantage Tactical Munitions", "Arms"),
    ("Ammunition Gland", "Arms"),
    ("Cursed Torch", "Arms"),
    # Legs
    ("Speed Enhancer Gland", "Legs"),
    ("Speed Enhancer Node Cluster", "Legs"),
    ("Speed Enhancer Total Organ Package", "Legs"),
    ("Alien Leg Wetware", "Legs"),
    ("Pneumatic Legs", "Legs"),
    ("Vertical Entry Device", "Legs"),
    ("Icaros Machine", "Legs"),
    ("Gunkboosters", "Legs"),
    ("Funkgrunters", "Legs"),
    ("Microbial Oil Secretion Glands", "Legs"),
    # Special
    ("House", "Special"),
]

def load_save_file():
    global save_file_path
    try:
        with open(save_file_path, "r") as file:
            save_data = file.read()
            return json.loads("{" + save_data.split("{", 1)[1])
    except FileNotFoundError: # If the save file is not found, ask the user to enter the path to the save file
        print(Fore.RED + f"File {save_file_path} was not found." + Style.RESET_ALL)
        new_path = input("Please enter the path to the savegame.save file: ")
        try:
            with open(new_path, "r") as file:
                save_data = file.read()
                save_file_path = new_path  # Update the save file path
                return json.loads("{" + save_data.split("{", 1)[1])
        except FileNotFoundError:
            print(Fore.RED + f"File {save_file_path} was not found." + Style.RESET_ALL)
            return None

def load_stocks_file():
    global stocks_file_path
    try:
        with open(stocks_file_path, "r") as file:
            stocks_data = json.load(file)
            # Remove spaces from keys
            stocks_data = {key.strip(): value for key, value in stocks_data.items()}
            return stocks_data
    except FileNotFoundError: # If the save file is not found, ask the user to enter the path to the save file
        print(Fore.RED + f"File {stocks_file_path} was not found." + Style.RESET_ALL)
        new_path = input("Please enter the path to the stocks.save file: ")
        try:
            with open(new_path, "r") as file:
                stocks_data = json.load(file)
                # Remove spaces from keys
                stocks_data = {key.strip(): value for key, value in stocks_data.items()}
                stocks_file_path = new_path  # Update the save file path
                return stocks_data
        except FileNotFoundError:
            print(Fore.RED + f"File {stocks_file_path} was not found." + Style.RESET_ALL)
            return None

def save_save_file(data):
    save_data = json.dumps(data, separators=(",", ":"))
    with open(save_file_path, "w") as file:
        file.write('{"' + save_data.split('{"', 1)[1])

def save_stocks_file(data):
    stocks_data = json.dumps(data, separators=(",", ":"))
    with open(stocks_file_path, "w") as file:
        file.write('{"' + stocks_data.split('{"', 1)[1])

def print_status(save_data):
    levels_unlocked = save_data["levels_unlocked"]
    weapons_unlocked = sum(save_data["weapons_unlocked"])
    money = save_data["money"]
    implants_unlocked = save_data["implants_unlocked"]

    difficulty_mapping = {
        "soul": "Divine Light", # Default difficulty
        "hell_discovered": "Flesh Automation", # Second easiest difficulty
        "husk": "Power In Misery", # Easiest difficulty
        "hope": "Hope Eradicated" # Secret hardest difficulty
    }

    current_difficulty = "Unknown"  # If no difficulty is found, set it to unknown (should never happen)

    for key, value in difficulty_mapping.items():
        if save_data.get(key):
            current_difficulty = value
            break
    
    life_death_symbol = "LIFE" if not save_data.get("death") else "DEATH"
    symbol_color = Fore.GREEN if life_death_symbol == "LIFE" else Fore.RED
    stocks_data = load_stocks_file()

    print("Cruelty Squad Save Editor created by Aholicknight")
    print("Current Levels Unlocked:", Fore.RED + str(levels_unlocked) + Style.RESET_ALL)
    print("Number of Weapons Unlocked:", Fore.RED + f"{weapons_unlocked}/{len(save_data['weapons_unlocked'])}" + Style.RESET_ALL)
    print("Current Money:", Fore.GREEN + str(money) + Style.RESET_ALL)
    if stocks_data is not None:
            owned_stocks_str = ", ".join([f"{ticker.strip()} ({Fore.GREEN}{stocks_data[ticker]['owned']}{Style.RESET_ALL})" for ticker in stocks_data if isinstance(stocks_data[ticker], dict) and 'owned' in stocks_data[ticker] and stocks_data[ticker]['owned'] > 0])
            print(f"Current Stocks Owned: {owned_stocks_str}")
    print("Current Implants Unlocked:", Fore.RED + f"{len(implants_unlocked)}/{len(IMPLANTS)}" + Style.RESET_ALL)
    print("Current Difficulty:", Fore.RED + str(current_difficulty) + Style.RESET_ALL)
    print("Current Life/Death Symbol:", symbol_color + str(life_death_symbol) + Style.RESET_ALL)

def clear_console():
    command = 'cls' if os.name == 'nt' else 'clear'
    os.system(command)

def parse_number_selection(selection_str, max_value):
    tokens = [tok for tok in selection_str.replace(",", " ").split() if tok]
    if not tokens:
        return None, "No numbers provided."

    indices = []
    seen = set()
    for token in tokens:
        if "-" in token:
            parts = token.split("-")
            if len(parts) != 2 or not parts[0].isdigit() or not parts[1].isdigit():
                return None, f"Invalid range: '{token}'"
            start, end = int(parts[0]), int(parts[1])
            if start > end or start < 1 or end > max_value:
                return None, f"Range out of bounds (1-{max_value}): '{token}'"
            for num in range(start, end + 1):
                if num - 1 not in seen:
                    seen.add(num - 1)
                    indices.append(num - 1)
        elif token.isdigit():
            num = int(token)
            if num < 1 or num > max_value:
                return None, f"Number out of bounds (1-{max_value}): {num}"
            if num - 1 not in seen:
                seen.add(num - 1)
                indices.append(num - 1)
        else:
            return None, f"Invalid input: '{token}'"

    return indices, None

def edit_weapons_menu(save_data):
    search_filter = ""
    message = ""

    while True:
        clear_console()
        weapons_unlocked = save_data["weapons_unlocked"]
        total_weapons = len(weapons_unlocked)
        unlocked_count = sum(1 for unlocked in weapons_unlocked if unlocked)
        weapon_names = [
            WEAPONS[i] if i < len(WEAPONS) else f"Unknown Weapon #{i + 1}"
            for i in range(total_weapons)
        ]

        header = f"--- Edit Weapons ({unlocked_count}/{total_weapons} Unlocked) ---"
        if search_filter:
            header += f"  [Search: '{search_filter}']"
        print(header)

        matches_shown = 0
        for i, name in enumerate(weapon_names):
            if search_filter and search_filter.lower() not in name.lower():
                continue
            status = (
                Fore.GREEN + "[UNLOCKED]" + Style.RESET_ALL
                if weapons_unlocked[i]
                else Fore.RED + "[LOCKED]  " + Style.RESET_ALL
            )
            starter_tag = Fore.YELLOW + " (Starter)" + Style.RESET_ALL if i < STARTER_WEAPON_COUNT else ""
            print(f"{i + 1:2d}) {status} {name}{starter_tag}")
            matches_shown += 1

        if matches_shown == 0:
            print(Fore.YELLOW + "No weapons match the current filter." + Style.RESET_ALL)

        if message:
            print("\n" + message)
            message = ""

        print("\nCommands:")
        print("  <numbers>     - Toggle weapon(s) (e.g. 5, 12, 19 or 5-10)")
        print("  u <numbers>   - " + Fore.GREEN + "Unlock" + Style.RESET_ALL + " specific weapon(s)")
        print("  l <numbers>   - " + Fore.RED + "Lock" + Style.RESET_ALL + " specific weapon(s)")
        print("  all           - " + Fore.GREEN + "Unlock all" + Style.RESET_ALL + " weapons")
        print("  reset         - " + Fore.RED + "Lock all" + Style.RESET_ALL + " non-starter weapons")
        print("  search <text> - Filter by name (or 'clear' to show all)")
        print("  back / 0      - Return to main menu")

        raw_input = input("\nEnter command: ").strip()
        if not raw_input:
            continue

        lower_input = raw_input.lower()

        if lower_input in ("0", "b", "back"):
            break

        elif lower_input in ("a", "all"):
            save_data["weapons_unlocked"] = [True] * total_weapons
            save_save_file(save_data)
            message = Fore.GREEN + "All weapons unlocked." + Style.RESET_ALL

        elif lower_input == "reset":
            confirm = input(
                "Lock all non-starter weapons? ("
                + Fore.GREEN + "y" + Style.RESET_ALL + "/"
                + Fore.RED + "n" + Style.RESET_ALL + "): "
            ).strip().lower()
            if confirm == "y":
                save_data["weapons_unlocked"] = [
                    i < STARTER_WEAPON_COUNT for i in range(total_weapons)
                ]
                save_save_file(save_data)
                message = Fore.GREEN + "Reset weapons to starter loadout." + Style.RESET_ALL
            else:
                message = Fore.YELLOW + "No changes made." + Style.RESET_ALL

        elif lower_input == "clear":
            search_filter = ""

        elif lower_input in ("s", "search") or lower_input.startswith(("s ", "search ")):
            parts = raw_input.split(None, 1)
            search_filter = parts[1].strip() if len(parts) > 1 else ""

        else:
            mode = "toggle"
            selection_part = raw_input
            parts = raw_input.split(None, 1)
            if parts[0].lower() in ("u", "unlock"):
                mode = "unlock"
                selection_part = parts[1] if len(parts) > 1 else ""
            elif parts[0].lower() in ("l", "lock"):
                mode = "lock"
                selection_part = parts[1] if len(parts) > 1 else ""

            indices, error = parse_number_selection(selection_part, total_weapons)
            if error:
                message = Fore.RED + error + Style.RESET_ALL
                continue

            changed = []
            for idx in indices:
                if mode == "toggle":
                    weapons_unlocked[idx] = not weapons_unlocked[idx]
                elif mode == "unlock":
                    weapons_unlocked[idx] = True
                elif mode == "lock":
                    weapons_unlocked[idx] = False
                state_str = (
                    Fore.GREEN + "UNLOCKED" + Style.RESET_ALL
                    if weapons_unlocked[idx]
                    else Fore.RED + "LOCKED" + Style.RESET_ALL
                )
                changed.append(f"{weapon_names[idx]} -> {state_str}")

            save_save_file(save_data)
            if len(changed) <= 3:
                message = "Updated: " + ", ".join(changed)
            else:
                message = Fore.GREEN + f"Updated {len(changed)} weapons." + Style.RESET_ALL

def edit_implants_menu(save_data):
    slot_filter = None
    search_filter = ""
    message = ""
    slot_lookup = {slot.lower(): slot for slot in IMPLANT_SLOTS}
    known_implant_names = [name for name, _ in IMPLANTS]
    known_implant_set = set(known_implant_names)

    while True:
        clear_console()
        unlocked_set = set(save_data["implants_unlocked"])
        unlocked_known_count = sum(1 for name in known_implant_names if name in unlocked_set)

        header = f"--- Edit Implants ({unlocked_known_count}/{len(IMPLANTS)} Unlocked) ---"
        filters = []
        if slot_filter:
            filters.append(f"Slot: {slot_filter}")
        if search_filter:
            filters.append(f"Search: '{search_filter}'")
        if filters:
            header += "  [" + ", ".join(filters) + "]"
        print(header)

        matches_shown = 0
        last_slot = None
        for i, (name, slot) in enumerate(IMPLANTS):
            if slot_filter and slot != slot_filter:
                continue
            if search_filter and search_filter.lower() not in name.lower():
                continue
            if slot != last_slot:
                print(Fore.CYAN + f"\n=== {slot} ===" + Style.RESET_ALL)
                last_slot = slot
            status = (
                Fore.GREEN + "[UNLOCKED]" + Style.RESET_ALL
                if name in unlocked_set
                else Fore.RED + "[LOCKED]  " + Style.RESET_ALL
            )
            print(f"{i + 1:2d}) {status} {name}")
            matches_shown += 1

        if matches_shown == 0:
            print(Fore.YELLOW + "\nNo implants match the current filter." + Style.RESET_ALL)

        if message:
            print("\n" + message)
            message = ""

        print("\nCommands:")
        print("  <numbers>     - Toggle implant(s) (e.g. 5, 12, 35 or 1-5)")
        print("  u <numbers>   - " + Fore.GREEN + "Unlock" + Style.RESET_ALL + " specific implant(s)")
        print("  l <numbers>   - " + Fore.RED + "Lock" + Style.RESET_ALL + " specific implant(s)")
        print("  all           - " + Fore.GREEN + "Unlock all" + Style.RESET_ALL + " implants")
        print("  lockall       - " + Fore.RED + "Lock all" + Style.RESET_ALL + " implants")
        print("  head/torso/arms/legs/special - Filter by slot ('clear' to show all)")
        print("  search <text> - Filter by name (or 'clear' to reset filters)")
        print("  back / 0      - Return to main menu")

        raw_input = input("\nEnter command: ").strip()
        if not raw_input:
            continue

        lower_input = raw_input.lower()

        if lower_input in ("0", "b", "back"):
            break

        elif lower_input in slot_lookup:
            slot_filter = slot_lookup[lower_input]

        elif lower_input == "clear":
            slot_filter = None
            search_filter = ""

        elif lower_input in ("s", "search") or lower_input.startswith(("s ", "search ")):
            parts = raw_input.split(None, 1)
            search_filter = parts[1].strip() if len(parts) > 1 else ""

        elif lower_input in ("a", "all"):
            confirm = input(
                "Are you sure you want to unlock all implants? ("
                + Fore.GREEN + "y" + Style.RESET_ALL + "/"
                + Fore.RED + "n" + Style.RESET_ALL + "): "
            ).strip().lower()
            if confirm == "y":
                extra_implants = [x for x in save_data["implants_unlocked"] if x not in known_implant_set]
                save_data["implants_unlocked"] = list(known_implant_names) + extra_implants
                if isinstance(save_data.get("bonus_unlocked"), list) and "House" not in save_data["bonus_unlocked"]:
                    save_data["bonus_unlocked"].append("House")
                save_save_file(save_data)
                message = Fore.GREEN + "All implants unlocked." + Style.RESET_ALL
            else:
                message = Fore.YELLOW + "No changes made." + Style.RESET_ALL

        elif lower_input in ("lockall", "lock all"):
            confirm = input(
                "Are you sure you want to lock all implants? ("
                + Fore.GREEN + "y" + Style.RESET_ALL + "/"
                + Fore.RED + "n" + Style.RESET_ALL + "): "
            ).strip().lower()
            if confirm == "y":
                save_data["implants_unlocked"] = []
                save_save_file(save_data)
                message = Fore.GREEN + "All implants locked." + Style.RESET_ALL
            else:
                message = Fore.YELLOW + "No changes made." + Style.RESET_ALL

        else:
            mode = "toggle"
            selection_part = raw_input
            parts = raw_input.split(None, 1)
            if parts[0].lower() in ("u", "unlock"):
                mode = "unlock"
                selection_part = parts[1] if len(parts) > 1 else ""
            elif parts[0].lower() in ("l", "lock"):
                mode = "lock"
                selection_part = parts[1] if len(parts) > 1 else ""

            indices, error = parse_number_selection(selection_part, len(IMPLANTS))
            if error:
                message = Fore.RED + error + Style.RESET_ALL
                continue

            changed = []
            for idx in indices:
                name = IMPLANTS[idx][0]
                is_unlocked = name in save_data["implants_unlocked"]
                should_unlock = (not is_unlocked) if mode == "toggle" else (mode == "unlock")

                if should_unlock:
                    if not is_unlocked:
                        save_data["implants_unlocked"].append(name)
                    if name == "House" and isinstance(save_data.get("bonus_unlocked"), list) and "House" not in save_data["bonus_unlocked"]:
                        save_data["bonus_unlocked"].append("House")
                    state_str = Fore.GREEN + "UNLOCKED" + Style.RESET_ALL
                else:
                    save_data["implants_unlocked"] = [x for x in save_data["implants_unlocked"] if x != name]
                    state_str = Fore.RED + "LOCKED" + Style.RESET_ALL

                changed.append(f"{name} -> {state_str}")

            save_save_file(save_data)
            if len(changed) <= 3:
                message = "Updated: " + ", ".join(changed)
            else:
                message = Fore.GREEN + f"Updated {len(changed)} implants." + Style.RESET_ALL

def main():
    save_data = load_save_file()
    if save_data is None:
        return
    
    levels_unlocked = save_data["levels_unlocked"]
    weapons_unlocked = sum(save_data["weapons_unlocked"])
    money = save_data["money"]

    difficulty_mapping = {
        "soul": "Divine Light", # Default difficulty
        "hell_discovered": "Flesh Automation", # Second easiest difficulty
        "husk": "Power In Misery", # Easiest difficulty
        "hope": "Hope Eradicated" # Secret hardest difficulty
    }

    for key, value in difficulty_mapping.items():
        if save_data.get(key):
            current_difficulty = value
            break

    print_status(save_data)
    
    
    while True:
        
        print("\nOptions:")
        print("1) Edit levels unlocked")
        print("2) Edit Weapons")
        print("3) Edit Money")
        print("4) Edit Difficulty")
        print("5) Change Life/Death Symbol")
        print("6) Load/Backup Current Save File")
        print("7) Edit Implants")
        print("8) Edit Stocks")
        print("9) Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1": # unlock all levels
            new_levels_unlocked = int(input("Enter new levels unlocked (1-19): "))
            if 1 <= new_levels_unlocked <= 19:
                save_data["levels_unlocked"] = new_levels_unlocked
                save_save_file(save_data)
                print("Levels unlocked updated.")
                clear_console()
                print_status(save_data)
            else:
                print("Invalid input.")
        
        elif choice == "2": # edit weapons
            edit_weapons_menu(save_data)
            clear_console()
            print_status(save_data)
        
        elif choice == "3": # edit money
            new_money = float(input("Enter new money amount: "))
            save_data["money"] = new_money
            save_save_file(save_data)
            print("Money updated.")
            clear_console()
            print_status(save_data)
        
        elif choice == "4": # edit difficulty
            print("\nDifficulties:")
            print("1) Divine Light " + Fore.GREEN + "(default)" + Style.RESET_ALL)
            print("2) Flesh Automation " + Fore.YELLOW + "(second easiest difficulty)" + Style.RESET_ALL)
            print("3) Power In Misery " + Fore.GREEN + "(easiest difficulty)" + Style.RESET_ALL)
            print("4) Hope Eradicated " + Fore.RED + "(secret hardest difficulty)" + Style.RESET_ALL)
            print("5) Go back to the main menu")

            difficulty_choice = input("Enter your choice: ")

            difficulties = ["soul", "hell_discovered", "husk", "hope"]

            if 1 <= int(difficulty_choice) <= 4:
                for difficulty in difficulties:
                    save_data[difficulty] = False

                save_data[difficulties[int(difficulty_choice) - 1]] = True
                save_save_file(save_data)
                print("Difficulty updated.")
                clear_console()
                print_status(save_data)
            else:
                clear_console()
                print_status(save_data)

        elif choice == "5": # change life/death symbol
            print("\nLife/Death Symbols:")
            print("1) LIFE " + Fore.GREEN + "(default)" + Style.RESET_ALL)
            print("2) DEATH " + Fore.RED + "(secret)" + Style.RESET_ALL)
            print("3) Go back to the main menu")

            symbol_choice = input("Enter your choice: ")

            if 1 <= int(symbol_choice) <= 2:
                save_data["death"] = True if int(symbol_choice) == 2 else False
                save_save_file(save_data)
                print("Life/Death Symbol updated.")
                clear_console()
                print_status(save_data)
            else:
                clear_console()
                print_status(save_data)
        
        elif choice == "6": # create and load save file backup
            backup_file_path = save_file_path.replace('.save', '.bak')

            if os.path.exists(backup_file_path):
                creation_time = os.path.getctime(backup_file_path)
                creation_date = datetime.datetime.fromtimestamp(creation_time).strftime("%Y-%m-%d %I:%M:%S %p")
                print(Fore.YELLOW + f"Backup file created on {creation_date}" + Style.RESET_ALL)

            print("\nSave File Operations:")
            print(Fore.GREEN + "1) Backup current save file" + Style.RESET_ALL)
            print(Fore.RED + "2) Load from backup" + Style.RESET_ALL)
            print("3) Go back to the main menu")

            operation_choice = input("Enter your choice: ")

            if operation_choice == "1":
                if os.path.exists(backup_file_path): # delete existing backup file if it exists
                    os.remove(backup_file_path)
                with open(save_file_path, 'r') as original: data = original.read()
                with open(backup_file_path, 'w') as backup: backup.write(data)
                print("Backup created.")
            elif operation_choice == "2":
                with open(backup_file_path, 'r') as backup: data = backup.read()
                with open(save_file_path, 'w') as original: original.write(data)
                print("Backup loaded. Going back to main menu...")
                time.sleep(2) # wait 2 seconds before going back to main menu to print stats
                clear_console()
                print_status(save_data)
            else:
                clear_console()
                print_status(save_data)

        elif choice == "7": # edit implants
            edit_implants_menu(save_data)
            clear_console()
            print_status(save_data)

        elif choice == "8": # edit stocks
            stocks_data = load_stocks_file()
            print(Fore.GREEN + f"File {stocks_file_path} loaded." + Style.RESET_ALL)
            print(f"Last modified: {datetime.datetime.fromtimestamp(os.path.getmtime(stocks_file_path)).strftime('%Y-%m-%d %I:%M:%S %p')}")
            print(f"Last accessed: {datetime.datetime.fromtimestamp(os.path.getatime(stocks_file_path)).strftime('%Y-%m-%d %I:%M:%S %p')}")
            # print(f"Data: {stocks_data}")
            # Print the stock tickers
            tickers = [ticker.strip() for ticker in stocks_data.keys() if ticker not in ['fish_found', 'org_found']]
            tickers_str = ", ".join(tickers)
            print(f"Tickers: {tickers_str}")
            # Print the stocks owned
            owned_stocks_str = ", ".join([f"{ticker.strip()} ({Fore.GREEN}{stocks_data[ticker]['owned']}{Style.RESET_ALL})" for ticker in stocks_data if isinstance(stocks_data[ticker], dict) and 'owned' in stocks_data[ticker] and stocks_data[ticker]['owned'] > 0])
            print(f"Bought stocks: {owned_stocks_str}")
            stocks_data = load_stocks_file()
            if stocks_data is None:
                return
            while True:
                print("What do you want to do?")
                print("1. Edit stock")
                print("2. Remove stocks")
                print("3. Go back to the main menu")
                choice = input("Enter your choice: ")
                if choice == "1":
                    stock_name = input("Enter the stock name (Ticker): ").strip()  # remove leading and trailing spaces
                    if stock_name in stocks_data:
                        owned_stocks = input("Enter the number of owned stocks: ")
                        stocks_data[stock_name]['owned'] = int(owned_stocks)
                        save_stocks_file(stocks_data)
                        print(Fore.GREEN + f"Stock {stock_name} updated." + Style.RESET_ALL)
                    else:
                        print(Fore.RED + f"Stock {stock_name} was not found." + Style.RESET_ALL)
                elif choice == "2":
                    stock_name = input("Enter the stock name (Ticker): ").strip()  # remove leading and trailing spaces
                    if stock_name in stocks_data:
                        stocks_data[stock_name]['owned'] = 0
                        save_stocks_file(stocks_data)
                        print(Fore.GREEN + f"Stock {stock_name} removed." + Style.RESET_ALL)
                    else:
                        print(Fore.RED + f"Stock {stock_name} was not found." + Style.RESET_ALL)
                elif choice == "3":
                    clear_console()
                    print_status(save_data)
                    break # Go back to the main menu
                else:
                    print(Fore.RED + "Invalid choice." + Style.RESET_ALL)
                time.sleep(1)

        elif choice == "9": # exit
            break
        
        else: # if a number is invalid exit the save editor
            print("Invalid choice. Please enter a valid option.")
    
    save_save_file(save_data)
    print("Changes saved.")

if __name__ == "__main__":
    main()
