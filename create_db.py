import sqlite3

# Connect to SQLite database (creates the file if it doesn't exist)
conn = sqlite3.connect('flowers_store.db')
cursor = conn.cursor()

# Create Categories table
cursor.execute('''
CREATE TABLE IF NOT EXISTS Categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
''')

# Create Flowers table with Foreign Key
cursor.execute('''
CREATE TABLE IF NOT EXISTS Flowers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category_id INTEGER NOT NULL,
    price REAL,
    description TEXT,
    FOREIGN KEY (category_id) REFERENCES Categories(id)
)
''')

# Insert sample data into Categories
categories_data = [
    ('Roses',),
    ('Tulips',),
    ('Lilies',)
]

cursor.executemany('INSERT INTO Categories (name) VALUES (?)', categories_data)

# Insert sample data into Flowers
flowers_data = [
    ('Red Rose', 1, 10.99, 'Beautiful red rose'),
    ('White Tulip', 2, 8.50, 'Elegant white tulip'),
    ('Pink Lily', 3, 12.00, 'Fragrant pink lily'),
    ('Yellow Rose', 1, 11.50, 'Bright yellow rose'),
    ('Purple Tulip', 2, 9.00, 'Vibrant purple tulip')
]

cursor.executemany('INSERT INTO Flowers (name, category_id, price, description) VALUES (?, ?, ?, ?)', flowers_data)

# Commit changes and close connection
conn.commit()
conn.close()

print("Database 'flowers_store.db' created successfully with tables and sample data.")