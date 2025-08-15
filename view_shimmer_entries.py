import sqlite3

def view_shimmers():
    conn = sqlite3.connect("shimmer.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM shimmers ORDER BY rowid DESC")
    rows = cursor.fetchall()

    print("\n🕯️ Saved Shimmer Entries:")
    for row in rows:
        print(f"\n🌀 ID: {row[0]}")
        print(f"📜 Type: {row[1]}")
        print(f"🌤️ Present: {row[2]}")
        print(f"🔮 Shimmer: {row[3]}")
        print(f"🖼️ Image: {row[4]}")
        print(f"🏷️ Tags: {row[5]}")
    conn.close()

if __name__ == "__main__":
    view_shimmers()
