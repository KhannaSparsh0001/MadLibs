import sqlite3

ml_db = sqlite3.connect("MadLibs.db")
c = ml_db.cursor()

c.execute('''CREATE TABLE PlayerInfo 
             (ID, Name, Password, IsAuthor)''')

c.execute('''CREATE TABLE AuthorInfo
              (ID, MadLib File Name)''')

c.execute('''INSERT INTO PlayerInfo VALUES (1, 'Sparsh Khanna', 'sparshkhanna', 'Y')''')

ml_db.commit()

ml_db.close()
