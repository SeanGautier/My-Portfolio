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
# The `Player` class represents an individual baseball player with attributes like `playerID`, 
# `batOrder`, `firstName`, `lastName`, `position`, `atBats`, and `hits`. It includes methods to calculate 
# the player's full name, batting average, and to increment their stats (at-bats and hits).
# 
# Description:
# The `Lineup` class manages a collection of `Player` objects. It provides methods to add, remove, 
# move, and edit players in the lineup. It also includes a method to retrieve all players and supports 
# iteration over the players for easy access.


# Player & Lineup Classes - objects.py


class Player:
    def __init__(self, playerID, batOrder, firstName, lastName, position, atBats, hits):
        self.playerID = playerID
        self.batOrder = batOrder
        self.firstName = firstName
        self.lastName = lastName
        self.position = position
        self.atBats = atBats
        self.hits = hits

    def full_name(self):
        return f"{self.firstName} {self.lastName}"

    def batting_average(self):
        return round(self.hits / self.atBats, 3) if self.atBats > 0 else 0.0

    def increment_stats(self, atBats=0, hits=0):
        self.atBats += atBats
        self.hits += hits

class Lineup:
    def __init__(self):
        self.players = []

    def add_player(self, player):
        self.players.append(player)

    def remove_player(self, playerID):
        self.players = [p for p in self.players if p.playerID != playerID]

    def move_player(self, playerID, new_batOrder):
        player = next((p for p in self.players if p.playerID == playerID), None)
        if player:
            player.batOrder = new_batOrder
            self.players.sort(key=lambda p: p.batOrder)

    def edit_player(self, playerID, **kwargs):
        player = next((p for p in self.players if p.playerID == playerID), None)
        if player:
            for key, value in kwargs.items():
                setattr(player, key, value)

    def get_players(self):
        return self.players

    def __iter__(self):
        return iter(self.players)