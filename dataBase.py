import sqlite3
con = sqlite3.connect("database.db")

cur = con.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS player(hits, accuracy, sessionID, sessionHits , sessionAccuracy,timestamp)")

highestScore = 0 
for row in cur.execute("SELECT hits FROM player"):
    highestScore = row[0]

highestAccuracy = 0 
for row in cur.execute("SELECT accuracy FROM player"):
    highestAccuracy = row[0]

addSession = 0 
try:
    for row in cur.execute("SELECT sessionID FROM player"):
        addSession = row[0] + 1
except TypeError:
    addSession += 1
except sqlite3.OperationalError:
    addSession += 1 

class database:
    def __init__(self, currentHits, currentAccuracy, currentTimeStamp):
        self.hits = currentHits 
        self.accuracy = currentAccuracy
        self.timeStamp = currentTimeStamp

    def saveGameHistory(self):
        cur.execute("""
            INSERT INTO player (sessionID, sessionHits, sessionAccuracy, timestamp)
            VALUES (?, ?, ?, ?)
        """, (addSession, self.hits, self.accuracy, self.timeStamp))
        con.commit()

    def saveHighestHits(self):
        if highestScore is None:
            cur.execute("""
                INSERT INTO player (hits, accuracy)
                VALUES (?, ?)
            """, (self.hits, self.accuracy))
            con.commit()

        elif self.hits > highestScore:
            cur.execute("DELETE FROM player WHERE hits = ?", (highestScore,))
            con.commit()

            cur.execute("""
                INSERT INTO player (hits, accuracy)
                VALUES (?, ?)
            """, (self.hits, self.accuracy))
            con.commit()

    def saveHighestAccuracy(self):
        if highestAccuracy is None:
            cur.execute(
                """INSERT INTO player (hits, accuracy)
                VALUES (?, ?)""",
                (self.hits, self.accuracy)
            )
            con.commit()  
        elif self.accuracy > highestAccuracy:
            cur.execute("DELETE FROM player WHERE accuracy = ?", (highestAccuracy,))
            con.commit()
            cur.execute(
                """INSERT INTO player VALUES (hits, accuracy) VALUES (?, ?)""",
                (self.hits, self.accuracy)
            )
            con.commit()

    def getHighestHits(self):
        for row in cur.execute("SELECT hits FROM player"):
            return str(row[0])
        
    def getHighestAccuracy(self):
        for row in cur.execute("SELECT accuracy FROM player"):
            return str(row[0])

    def getSessionHistory(self):
        history = ""
        for row in cur.execute("SELECT sessionID, sessionHits, sessionAccuracy,  timestamp FROM player"):
            history += "Session " + str(row[0]) + " " + "hits " + str(row[1]) + " " + "Accuracy " + str(row[2]) + " " + str(row[3]) + "\n"
        return history
        
# userHits = int(input("Enter hits: "))
# userAccuracy = int(input("Enter accuracy: "))

# #Delete if hits is greater than current hits
# highestScore = 0 
# for row in cur.execute("SELECT hits FROM player"):
#     highestScore = row[0]

# if userHits > highestScore:
#     cur.execute("DELETE FROM player WHERE hits = ?", (highestScore,))
#     con.commit()

#     cur.execute(
#         "INSERT INTO player VALUES (?, ?)",
#         (userHits, userAccuracy)
#     )
#     con.commit()

#DELETE
# cur.execute("DELETE FROM player WHERE hits = ?", (22,))
# con.commit()

# cur.execute("DELETE FROM player WHERE accuracy = ?", (28,))
# con.commit()

# for row in cur.execute("SELECT hits, accuracy FROM player"):
#     print(row)

# con.close()
