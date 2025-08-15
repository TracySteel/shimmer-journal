import sqlite3

conn = sqlite3.connect("shimmer.db")
cursor = conn.cursor()

# Check if 'timestamp' column already exists
cursor.execute("PRAGMA table_info(shimmers)")
columns = [col[1] for col in cursor.fetchall()]

if 'timestamp' not in columns:
    cursor.execute("ALTER TABLE shimmers ADD COLUMN timestamp DATETIME DEFAULT CURRENT_TIMESTAMP")
    print("🕯️ Timestamp column added.")
else:
    print("✅ Timestamp column already exists.")

conn.commit()
conn.close()
