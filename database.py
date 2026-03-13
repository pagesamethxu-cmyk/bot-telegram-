import sqlite3
def get_db():
    conn = sqlite3.connect
    conn.row_factory = sqlite3.Row

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS accounts
                      (id INTEGER PRIMARY KEY AUTOINCREMENT, category TEXT, price REAL,
                       email TEXT, password TEXT, photo_id TEXT, sold INTEGER DEFAULT 0)''')
    conn.commit()
    conn.close()