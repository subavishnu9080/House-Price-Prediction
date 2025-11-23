import sqlite3

# Connect to database
conn = sqlite3.connect('hunter_properties.db')
cursor = conn.cursor()

# Get table information
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print("Database Tables:", tables)

# Get total count
cursor.execute("SELECT COUNT(*) FROM properties")
count = cursor.fetchone()
print("Total Properties:", count[0])

# Get sample data
cursor.execute("SELECT * FROM properties LIMIT 3")
rows = cursor.fetchall()
print("\nSample Data (First 3 records):")
for row in rows:
    print(row)

# Get database statistics
cursor.execute("SELECT COUNT(DISTINCT location) FROM properties")
locations = cursor.fetchone()
print("\nUnique Locations:", locations[0])

cursor.execute("SELECT COUNT(DISTINCT property_type) FROM properties")
types = cursor.fetchone()
print("Property Types:", types[0])

cursor.execute("SELECT MIN(price), MAX(price), AVG(price) FROM properties")
price_stats = cursor.fetchone()
print("Price Range: Min =", price_stats[0], ", Max =", price_stats[1], ", Avg =", int(price_stats[2]))

conn.close()
