import sqlite3

class Ledger:
    def __init__(self,db_name="expenses.db"):
        self.db_name=db_name
        self.create_tables()

    def get_connection(self):
        conn=sqlite3.connect(self.db_name)
        conn.execute("PRAGMA Foreign_keys=ON")
        return conn
    def create_tables(self):
        conn=self.get_connection()
        cursor=conn.cursor()
        #table 1: users
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users(
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
            )
        """)
        #table 2: categories
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories(
            category_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            budget_limit REAL NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        """)
        #table 3:transactions
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions(
            txn_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            category_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            date TEXT NOT NULL,
            note TEXT,
            FOREIGN KEY (user_id) REFERENCES users(user_id),
            FOREIGN KEY (category_id) REFERENCES categories(category_id)
            )
        """)

        conn.commit()
        conn.close()


ledger=Ledger()
print("Databse and 3 tables are ready")
