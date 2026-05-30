"""
PythonSQLUserInterface
This program allows the user to edit a database containing a lot of popular video games.
5/22/26
"""
# Imports
import sqlite3
from unittest import result
# SQL Prep
connection = sqlite3.connect("database.db")
cursor = connection.cursor()
results = cursor.execute("Select * from videogames")
columns = cursor.execute("pragma table_info('videogames')")
#print(columns.fetchall())
#print(results.fetchall())
#for i in results:
    #print(i)
# Try, and catch later, that doesn't work
try:
    # Asks the player what they want to do
    WhatDoYouWantToDo = input("What do you want to do? (type 'exit' to exit) ")
    while WhatDoYouWantToDo != "exit":
        # If they want to add, type 'add', and put in all the information neccesary.
        if WhatDoYouWantToDo == "add":
            GameName = input("Enter the name of the game: ")
            GameRating = input("Enter the rating of the game: ")
            GameGenre = input("Enter the genre of the game: ")
            GameCompany = input("Enter the company of the game: ")
            GameCountry = input("Enter the country of the game: ")
            cursor.execute("INSERT INTO videogames (game, rating, genre, company, country) VALUES (?, ?, ?, ?, ?)", (GameName, GameRating, GameGenre, GameCompany, GameCountry))
            connection.commit()
        # Delete any game, takes in GameName.
        elif WhatDoYouWantToDo == "delete":
            GameName = input("Enter the name of the game to delete: ")
            cursor.execute("DELETE FROM videogames WHERE game = ?", (GameName,))
            connection.commit()
        # Select a game to see the stats of.
        elif WhatDoYouWantToDo == "select":
            GameName = input("Enter the name of the game to select: ")
            gameStats = cursor.execute("SELECT * FROM videogames WHERE game = ?", (GameName,))
            print(gameStats.fetchall())
        # The only one that *technichally* doesn't take in anything. Returns all the stats for all the videogames.
        elif WhatDoYouWantToDo == "all":
            results = cursor.execute("SELECT * FROM videogames")
            for i in results:
                print(i)
        WhatDoYouWantToDo = input("What do you want to do? (type 'exit' to exit) ")
        
    connection.close()
# Second part to the comment from line 18, excepts the keyboardinterrupt. DO NOT USE () AFTER OR IT WILL BREAK.
except KeyboardInterrupt:
    print("\nType 'exit' instead")
    connection.close()
# Go through this project and two other projects and put comments in your code, explain what they do, what they take in, what they do, along with a comment at the top of the code explaining what the program does, ect.
    #[(0, 'game', 'TEXT', 0, None, 0), (1, 'rating', 'REAL', 0, None, 0), (2, 'genre', 'TEXT', 0, None, 0), (3, 'company', 'TEXT', 0, None, 0), (4, 'country', 'TEXT', 0, None, 0)]