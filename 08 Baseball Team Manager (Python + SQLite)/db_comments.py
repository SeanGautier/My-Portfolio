import sqlite3
from contextlib import closing

from Objects import Player, Lineup

conn = None


def connect():
    global conn
    if not conn:
        DB_FILE = "player_db.sqlite"
        conn = sqlite3.connect(DB_FILE)
        conn.row_factory = sqlite3.Row


def close():
    if conn:
        conn.close()


def get_players():
    return None #remove this line when code is added.
    # SQL statement to select all 7 fields for all players

    # Use a with statement to execute the query

    # Create a lineup object
    # use a loop to populate the lineup object with player objects
    # return the lineup object



def get_player(playerID):
    return None #remove this line when code is added.
    # SQL statement to select all 7 fields for a player

    #  Use a with statement to execute the query & return a player object if the player exists


def add_player(player):
    return None #remove this line when code is added.
    # SQL statement to insert 6 fields for a player added to the table

    # Use a with statement to execute the query


def delete_player(player):
    return None #remove this line when code is added.
    # SQL statement to delete a single player


    # Use a with statement to execute the query



def update_bat_order(lineup):
    return None #remove this line when code is added.
    # Use a loop to call a SQL statement that updates
    # the batOrder for each player based on their playerID

    # Use a with statement to execute the query


def update_player(player):
    return None #remove this line when code is added.
    # SQL statement to update 6 fields of a player based on the playerID

    # Use a with statement to execute the query


def main():
    # code to test the get_players function
    connect()
    players = get_players()
    if players != None:
        for player in players:
            print(player.batOrder, player.firstName, player.lastName,
                  player.position, player.atBats, player.hits, player.getBattingAvg())
    else:
        print("Code is needed for the get_players function.")

if __name__ == "__main__":
    main()
