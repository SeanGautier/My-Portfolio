# -*- coding: utf-8 -*-
"""
Created on Wed Dec  4 20:36:35 2024

@author: sgaut
"""

# Sean Michael Gautier
# Project4_Baseball_Management_Application_v4_SMG
# Part 3/3
# 12/08/2024
# Description: 
# This file contains functions for handling database operations related to baseball players using SQLite. 
# 
# Description: 
# It includes functions to retrieve all players from the database, add a new player, delete a player, 
# update a player's details (such as position, at-bats, or hits), and update a player's batting order.


# Data Handleing - db.py


import sqlite3
import os
from objects import Player

DB_PATH = os.path.join(os.path.dirname(__file__), "player_db.sqlite")  # Configurable path to the SQLite database

def get_players():
    """Retrieve all players from the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Player")
    players = cursor.fetchall()
    conn.close()
    return players

def add_player(batOrder, firstName, lastName, position, atBats, hits):
    """Add a new player to the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Player (batOrder, firstName, lastName, position, atBats, hits) VALUES (?, ?, ?, ?, ?, ?)",
                   (batOrder, firstName, lastName, position, atBats, hits))
    conn.commit()
    conn.close()

def delete_player(playerID):
    """Delete a player from the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Player WHERE playerID = ?", (playerID,))
    conn.commit()
    conn.close()

def update_player(playerID, position=None, atBats=None, hits=None):
    """Update a player's position, atBats, or hits."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    # Updating only the provided fields
    query = "UPDATE Player SET"
    params = []
    if position is not None:
        query += " position = ?,"
        params.append(position)
    if atBats is not None:
        query += " atBats = ?,"
        params.append(atBats)
    if hits is not None:
        query += " hits = ?,"
        params.append(hits)
    query = query.rstrip(",")  # Remove the trailing comma
    query += " WHERE playerID = ?"
    params.append(playerID)

    cursor.execute(query, tuple(params))
    conn.commit()
    conn.close()

def update_bat_order(playerID, new_batOrder):
    """Update the batting order for a player."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE Player SET batOrder = ? WHERE playerID = ?", (new_batOrder, playerID))
    conn.commit()
    conn.close()

def write_lineup_to_file(lineup):
    """Write the lineup to the database."""
    for player in lineup.get_players():
        update_player(player.playerID, position=player.position, atBats=player.atBats, hits=player.hits)
    conn = sqlite3.connect(DB_PATH)
    conn.commit()
    conn.close()
    
