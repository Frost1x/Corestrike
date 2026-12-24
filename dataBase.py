import sqlite3
con = sqlite3.connect("database.db")

cur = con.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS player(hits, accuracy)")

highestScore = 0 
for row in cur.execute("SELECT hits FROM player"):
    highestScore = row[0]

highestAccuracy = 0 
for row in cur.execute("SELECT accuracy FROM player"):
    highestAccuracy = row[0]

class database:
    def __init__(self, currentHits, currentAccuracy):
        self.hits = currentHits 
        self.accuracy = currentAccuracy

    def saveHighestHits(self):
        if self.hits > highestScore:
            cur.execute("DELETE FROM player WHERE hits = ?", (highestScore,))
            con.commit()
            cur.execute(
                "INSERT INTO player VALUES (?, ?)",
                (self.hits, self.accuracy)
            ) 
            con.commit()

    def saveHighestAccuracy(self):
        if self.accuracy > highestAccuracy:
            cur.execute("DELETE FROM player WHERE accuracy = ?", (highestAccuracy,))
            con.commit()
            cur.execute(
                "INSERT INTO player VALUES (?, ?)",
                (self.hits, self.accuracy)
            )
            con.commit()

    def getHighestHits(self):
        for row in cur.execute("SELECT hits FROM player"):
            print("Highest Score: " + str(row[0]))
        
    def getHighestAccuracy(self):
        for row in cur.execute("SELECT accuracy FROM player"):
            print("Highest Accuracy: " + str(row[0]))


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
