
import sqlite3

# Connect to database
connection = sqlite3.connect("Shop.db")

# Enable foreign keys
connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

# 1. Customers Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    image TEXT,
    phone TEXT
)
""")

# 2. factor Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS factor (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cid INTEGER,
    fdate TEXT NOT NULL,
    ftotal REAL NOT NULL DEFAULT 0,
    FOREIGN KEY (cid)
    REFERENCES Customers(id)
)
""")

# 3. Products Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    Price REAL NOT NULL
)
""")

# 4. InvoiceDetails Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS InvoiceDetails (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fid INTEGER,
    pid INTEGER,
    no INTEGER NOT NULL,
    Price REAL NOT NULL,
    total REAL,
    FOREIGN KEY (fid)
    REFERENCES factor(id),
    FOREIGN KEY (pid)
    REFERENCES Products(id)
)
""")

# Save changes
connection.commit()

print("All 4 tables created successfully!")

# Close connection
connection.close()
