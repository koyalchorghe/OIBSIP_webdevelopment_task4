# file: add_column.py
import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("ALTER TABLE users ADD COLUMN full_name TEXT")
conn.commit()
conn.close()

print("Column 'full_name' added successfully!")
