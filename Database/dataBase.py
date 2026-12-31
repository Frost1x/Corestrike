import sqlite3
con = sqlite3.connect("database.db")

cur = con.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS player(hits, accuracy, reactionTime, sessionID, sessionHits , sessionAccuracy,timestamp)")

highestHits = 0 
for row in cur.execute("SELECT hits FROM player"):
    highestHits = row[0]

highestAccuracy = 0 
for row in cur.execute("SELECT accuracy FROM player"):
    highestAccuracy = row[0]

highestReactionTime = 0 
for row in cur.execute("SELECT reactionTime FROM player"):
    highestReactionTime = row[0]

addSession = 1
for row in cur.execute("SELECT sessionID FROM player WHERE sessionID IS NOT NULL"):
    addSession = row[0] + 1

class database:
    def __init__(self, currentHits, currentAccuracy, currentReactionTime, currentTimeStamp):
        self.hits = currentHits 
        self.accuracy = currentAccuracy
        self.timeStamp = currentTimeStamp
        self.reactionTime = currentReactionTime

    def saveGameHistory(self):
        cur.execute("""
            INSERT INTO player (sessionID, sessionHits, sessionAccuracy, timestamp)
            VALUES (?, ?, ?, ?)
        """, (addSession, self.hits, self.accuracy, self.timeStamp))
        con.commit()

    def saveHighestHits(self):
        if highestHits is None:
            cur.execute(
                """INSERT INTO player (hits, accuracy, reactionTime) VALUES (?, ?, ?)""",
                (self.hits, self.accuracy, self.reactionTime)
            ) 
            con.commit()
        elif self.hits > highestHits:
            cur.execute("DELETE FROM player WHERE hits = ?", (highestHits,))
            con.commit()
            cur.execute(
                """INSERT INTO player (hits, accuracy, reactionTime) VALUES (?, ?, ?)""",
                (self.hits, self.accuracy, self.reactionTime)
            ) 
            con.commit()

    def saveHighestAccuracy(self):
        if highestAccuracy is None:
            cur.execute(
                """INSERT INTO player (hits, accuracy, reactionTime) VALUES (?, ?, ?)""",
                (self.hits, self.accuracy, self.reactionTime)
            )
            con.commit()
        elif self.accuracy > highestAccuracy:
            cur.execute("DELETE FROM player WHERE accuracy = ?", (highestAccuracy,))
            con.commit()
            cur.execute(
                """INSERT INTO player (hits, accuracy, reactionTime) VALUES (?, ?, ?)""",
                (self.hits, self.accuracy, self.reactionTime)
            )
            con.commit()
    
    def saveHighestReactionTime(self):
        if highestReactionTime is None:
            cur.execute(
                """INSERT INTO player (hits, accuracy, reactionTime)""",
                (self.hits, self.accuracy, self.reactionTime)
            )
            con.commit()
        elif self.reactionTime > highestReactionTime:
            cur.execute("DELETE FROM player WHERE reactionTime = ?", (highestReactionTime))
            con.commit()
            cur.execute(
                """INSERT INTO player (hits, accuracy, reactionTime)""",
                (self.hits, self.accuracy, self.reactionTime)
            )
            con.commit()
    
    def getHighestHits(self):
        for row in cur.execute("SELECT hits FROM player WHERE hits IS NOT NULL"):
            return str(row[0])
        
    def getHighestAccuracy(self):
        for row in cur.execute("SELECT accuracy FROM player WHERE hits IS NOT NULL"):
            return str(row[0])

    def getHighestReactionTIme(self):
        for row in cur.execute("SELECT reactionTime FROM player WHERE hits IS NOT NULL"):
            return str(row[0])
        
    def getSessionHistory(self):
        history = []
        for row in cur.execute("SELECT sessionID, sessionHits, sessionAccuracy,  timestamp FROM player"):
            history.append("Session " + str(row[0]) + " " + "hits " + str(row[1]) + " " + "Accuracy " + str(row[2]) + "%" + " " + str(row[3]))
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
# cur.execute("DELETE FROM player WHERE hits = ?", (6,))
# con.commit()

# for row in cur.execute("SELECT hits, accuracy FROM player"):
#     print(row)

# con.close()
