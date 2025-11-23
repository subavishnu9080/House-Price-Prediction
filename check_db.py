import sqlite3

# Connect to database
conn = sqlite3.connect('hunter_properties.db')
cursor = conn.cursor()

# Get table information
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print("📊 Database Tables:", tables)

# Get total count
cursor.execute("SELECT COUNT(*) FROM properties")
count = cursor.fetchone()
print("🏠 Total Properties:", count[0])

# Get sample data
cursor.execute("SELECT * FROM properties LIMIT 5")
rows = cursor.fetchall()
print("\n📋 Sample Data (First 5 records):")
print("ID | Location | Type | Area | Bedrooms | Bathrooms | Price | Description")
print("-" * 80)
for row in rows:
    print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]} | {row[6]} | {row[7][:30]}...")

# Get database statistics
cursor.execute("SELECT COUNT(DISTINCT location) FROM properties")
locations = cursor.fetchone()
print(f"\n📍 Unique Locations: {locations[0]}")

cursor.execute("SELECT COUNT(DISTINCT property_type) FROM properties")
types = cursor.fetchone()
print(f"🏢 Property Types: {types[0]}")

cursor.execute("SELECT MIN(price), MAX(price), AVG(price) FROM properties")
price_stats = cursor.fetchone()
print(f"💰 Price Range: ₹{price_stats[0]:,","₹{price_stats[1]:,","₹{price_stats[2]:,.0f}")

conn.close()
