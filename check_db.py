import sqlite3

conn = sqlite3.connect("medivault.db")
cur = conn.cursor()

print("\nPatients:")
for row in cur.execute("SELECT * FROM patients"):
    print(row)

print("\nVisits:")
for row in cur.execute("SELECT * FROM visits"):
    print(row)

print("\nBilling:")
for row in cur.execute("SELECT * FROM billing"):
    print(row)

conn.close()
