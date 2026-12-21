import sqlite3
con = sqlite3.connect("database.db")

cur = con.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS player(hits, accuracy)")

class database:
    def __init__(self, currentShots, currentAccuracy):
        self.shots = currentShots 
        self.accuracy = currentAccuracy

    def saveHighest(self):
        highestScore = 0 
        for row in cur.execute("SELECT hits FROM player"):
            highestScore = row[0]
            if self.shots > highestScore:
                cur.execute("DELETE FROM player WHERE hits = ?", (highestScore,))
                con.commit()
                cur.execute(
                    "INSERT INTO player VALUES (?, ?)",
                    (self.shots, self.accuracy)
                ) 
                con.commit()

    def getHighestShots(self):
        for row in cur.execute("SELECT hits FROM player"):
            print("Highest Score: " + row)
        #con.close()

    def getHighestAccuracy(self):
        pass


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
# cur.execute("DELETE FROM player WHERE hits = ?", (5,))
# con.commit()

# for row in cur.execute("SELECT hits, accuracy FROM player"):
#     print(row)

# con.close()
