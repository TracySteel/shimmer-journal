import sqlite3
from datetime import datetime

# Connect to the shimmer.db
conn = sqlite3.connect("../shimmer.db")
cursor = conn.cursor()

# Fetch only Reflection entries
cursor.execute("SELECT * FROM shimmers WHERE entry_type = 'Reflection' ORDER BY timestamp DESC")
rows = cursor.fetchall()
# Close the connection
conn.close()

# Display reflections in a soft shimmered format
print("🪞 Soft Mirror – Reflections\n")

if not rows:
    print("No reflections found.\n")
else:
    for row in rows:
        print("🌀 ID:", row[0])
        print("📖 Type:", row[1])
        print("🌞 Present:", row[2])
        print("🔮 Shimmer:", row[3])
        print("🖼️ Image:", row[4])
        print("🏷️ Tags:", row[5])
        print("⏳ Timestamp:", row[6])
        print("\n" + "-" * 40 + "\n")
