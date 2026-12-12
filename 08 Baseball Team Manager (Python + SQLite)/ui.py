# -*- coding: utf-8 -*-
"""
Created on Wed Dec  4 20:36:36 2024

@author: sgaut
"""

# Sean Michael Gautier
# Project4_Baseball_Management_Application_v4_SMG
# Part 3/3
# 12/08/2024
# Description:
# This file handles the user interface for managing a baseball team's lineup. It provides an interactive menu 
# that allows users to view, add, remove, move, and edit players in the lineup.
# 
# Description:
# The `main` function initializes the program, sets up the lineup from the database, and loops through the menu options. 
# The user can interact with the lineup through various actions, such as adding or removing players, or editing player stats.
#
# Description:
# Additional functions include displaying the header with current and game dates, managing lineup display formatting,
# and saving any changes to the database after modifying player details. Error handling is incorporated to ensure valid inputs.


# User Interface - ui.py


import datetime
import objects
from objects import Lineup, Player
import db

SEPARATOR_LINE = "=" * 60
VALID_POSITIONS = ("C", "1B", "2B", "3B", "SS", "LF", "CF", "RF", "P")

def main():
    
    lineup = Lineup()
    players = db.get_players()
    for p in players:
        lineup.add_player(Player(*p))
    
    display_header()
    display_menu()
    
    while True:
        option = input("Menu option: ").strip()
        
        if option == '1':
            display_lineup(lineup)  # Display the lineup using Lineup object
        elif option == '2':
            add_player(lineup)  # Add a player using Lineup object
        elif option == '3':
            remove_player(lineup)  # Remove a player using Lineup object
        elif option == '4':
            move_player(lineup)  # Move a player using Lineup object
        elif option == '5':
            edit_player_position(lineup)  # Edit player position using Lineup object
        elif option == '6':
            edit_player_stats(lineup)  # Edit player stats using Lineup object
        elif option == '7':
            db.write_lineup_to_file(lineup)  # Save lineup to file
            print("Bye!")
            break
        else:
            print("Invalid option. Please select a valid menu option.")
            display_menu()

def display_header():
    """Displays the program header with the current date and optional game date."""
    current_date = datetime.date.today()
    print(SEPARATOR_LINE)
    print("Baseball Team Manager")
    print("\nCURRENT DATE:", current_date)

    # Prompt for game date
    game_date_str = input("GAME DATE: ")

    # If a date is entered, calculate days until the game
    if game_date_str:
        try:
            game_date = datetime.datetime.strptime(game_date_str, "%Y-%m-%d").date()
            days_until_game = (game_date - current_date).days
            if days_until_game >= 0:
                print(f"DAYS UNTIL GAME: {days_until_game}")
            else:
                print("The game date is in the past.")
        except ValueError:
            print("Invalid date format. Please enter the date in YYYY-MM-DD format.")
    else:
        print("No game date entered.")

def display_menu():
    """Displays the menu options."""
    print("\nMENU OPTIONS")
    print("1 – Display lineup")
    print("2 – Add player")
    print("3 – Remove player")
    print("4 – Move player")
    print("5 – Edit player position")
    print("6 – Edit player stats")
    print("7 - Exit program")
    print("\nPOSITIONS")
    print(", ".join(VALID_POSITIONS))
    print(SEPARATOR_LINE)

def display_lineup(lineup):
    """Displays the lineup in the specified format."""
    print(f"\n{'':<3}{'Player':<31}{'POS':<6}{'AB':>6}{'H':>6}{'AVG':>8}")
    print("-" * 60)
    
    # Display each player with aligned data
    for i, player in enumerate(lineup.get_players(), start=1):
        order_number = f"{i:<3}"
        name = player.full_name().ljust(31)
        position = player.position.ljust(6)
        at_bats = f"{player.atBats:>6}"
        hits = f"{player.hits:>6}"
        avg = f"{player.batting_average():.3f}".rjust(8)

        # Print each player's data row
        print(f"{order_number}{name}{position}{at_bats}{hits}{avg}")

    print("")  # Print a newline after the lineup

def add_player(lineup):
    """Adds a new player to the lineup."""
    name = input("Name: ")
    position = input("Position: ").upper()
    while position not in VALID_POSITIONS:
        position = input("Invalid position. Enter a valid position: ").upper()
    
    try:
        at_bats = int(input("At bats: "))
        hits = int(input("Hits: "))
    except ValueError:
        print("Invalid input. Please enter integer values for at bats and hits.")
        return

    if hits < 0 or hits > at_bats:
        print("Invalid stats. Hits cannot be negative or greater than at bats.")
        return
    
    new_player = Player(name.split()[0], name.split()[1], position, at_bats, hits)
    lineup.add_player(new_player)
    db.write_lineup_to_file(lineup)  # Write updated lineup to file
    print(f"{name} was added.")

def remove_player(lineup):
    """Removes a player from the lineup."""
    try:
        index = int(input("Enter a lineup number to remove: ")) - 1
    except ValueError:
        print("Invalid input. Please enter a valid lineup number.")
        return
    
    if 0 <= index < len(lineup.get_players()):
        removed_player = lineup.get_players()[index]
        lineup.remove_player(removed_player.playerID)
        db.write_lineup_to_file(lineup)  # Write updated lineup to file
        print(f"{removed_player.full_name()} was removed.")
    else:
        print("Invalid lineup number.")

def move_player(lineup):
    """Moves a player in the lineup."""
    try:
        index = int(input("Enter a lineup number to move: ")) - 1
        new_order = int(input("Enter new bat order: "))
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return
    
    if 0 <= index < len(lineup.get_players()):
        player_to_move = lineup.get_players()[index]
        lineup.move_player(player_to_move.playerID, new_order)
        db.write_lineup_to_file(lineup)  # Write updated lineup to file
        print(f"{player_to_move.full_name()} was moved to order {new_order}.")
    else:
        print("Invalid lineup number.")

def edit_player_position(lineup):
    """Edits the position of a player in the lineup."""
    try:
        index = int(input("Enter a lineup number to edit: ")) - 1
        new_position = input("Enter new position: ").upper()
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return

    if 0 <= index < len(lineup.get_players()):
        player = lineup.get_players()[index]
        player.position = new_position
        db.write_lineup_to_file(lineup)  # Write updated lineup to file
        print(f"{player.full_name()}'s position has been updated to {new_position}.")
    else:
        print("Invalid lineup number.")

def edit_player_stats(lineup):
    """Edits the stats of a player in the lineup."""
    try:
        index = int(input("Enter a lineup number to edit: ")) - 1
        new_at_bats = int(input("Enter new at bats: "))
        new_hits = int(input("Enter new hits: "))
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return

    if 0 <= index < len(lineup.get_players()):
        player = lineup.get_players()[index]
        player.increment_stats(atBats=new_at_bats, hits=new_hits)
        db.write_lineup_to_file(lineup)  # Write updated lineup to file
        print(f"{player.full_name()}'s stats have been updated.")
    else:
        print("Invalid lineup number.")


if __name__ == "__main__":
    main()