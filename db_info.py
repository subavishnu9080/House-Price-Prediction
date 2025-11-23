import sqlite3

def check_database():
    try:
        conn = sqlite3.connect('hunter_properties.db')
        cursor = conn.cursor()

        # Get all tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        print("📊 Database Tables:", tables)

        if tables:
            # Get properties table info
            cursor.execute("SELECT COUNT(*) FROM properties")
            count = cursor.fetchone()
            print("🏠 Total Properties:", count[0])

            # Get sample data
            cursor.execute("SELECT * FROM properties LIMIT 3")
            rows = cursor.fetchall()
            print("\n📋 Sample Data (First 3 records):")
            for i, row in enumerate(rows, 1):
                print(f"Record {i}: {row}")

            # Get statistics
            cursor.execute("SELECT COUNT(DISTINCT location) FROM properties")
            locations = cursor.fetchone()
            print(f"\n📍 Unique Locations: {locations[0]}")

            cursor.execute("SELECT COUNT(DISTINCT property_type) FROM properties")
            types = cursor.fetchone()
            print(f"🏢 Property Types: {types[0]}")

            cursor.execute("SELECT MIN(price), MAX(price), AVG(price) FROM properties")
            price_stats = cursor.fetchone()
            print(f"💰 Price Range: Min = ₹{price_stats[0]:,}, Max = ₹{price_stats[1]:,}, Avg = ₹{price_stats[2]:,.0f}")

        conn.close()
        print("\n✅ Database check completed successfully!")

    except Exception as e:
        print(f"❌ Error checking database: {e}")

if __name__ == "__main__":
    check_database()
