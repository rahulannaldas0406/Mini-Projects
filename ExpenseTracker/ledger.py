import sqlite3
from models import User, Category
from models import User, Category, Transaction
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


    def add_user(self,user):
        conn=self.get_connection()
        cursor=conn.cursor()

        cursor.execute(
            "INSERT INTO users (name) VALUES (?)",
            (user.name,)
        )
        user_id=cursor.lastrowid

        conn.commit()
        conn.close()
        print(f"user '{user.name}' saved with ID: {user_id}")
        return user_id

    def add_category(self,user_id,category):
        conn=self.get_connection()
        cursor=conn.cursor()

        cursor.execute(
            "INSERT INTO categories (user_id,name,budget_limit) VALUES (?,?,?)",
            (user_id,category.name,category.budget_limit)
        )
        category_id=cursor.lastrowid

        conn.commit()
        conn.close()
        print(f"category '{category.name}' saved with ID: {category_id} (limit: {category .budget_limit})")
        return category_id

    def add_transaction(self,user_id,category_id,txn):
        conn=self.get_connection()
        cursor=conn.cursor()

        cursor.execute("""
            INSERT INTO transactions (user_id,category_id,amount,date,note)
            VALUES(?,?,?,?,?)
            """,(user_id,category_id,txn.amount,txn.date,txn.note))

        cursor.execute(
            "SELECT name ,budget_limit FROM categories WHERE category_id=?",
            (category_id,)
        )
        cat_name,budget_limit=cursor.fetchone()

        month=txn.date[:7]

        cursor.execute(""" 
            SELECT SUM(amount)FROM transactions
            WHERE user_id=? AND category_id=? AND date LIKE ?
            """,(user_id,category_id,f"{month}%"))
        total_spent=cursor.fetchone()[0]

        conn.commit()
        conn.close()

        print(f"saved: {txn.date} | {cat_name} | {txn.amount} ({txn.note})")

        rem=budget_limit-total_spent
        if rem<0:
            print(f"ALERT! {cat_name} budget exceed by {abs(rem)}! (spent {total_spent}/Limit {budget_limit})")
        else:
            print(f"Remaining {cat_name} budget for {month}:{rem}")
ledger=Ledger()

u1=User("Ravi")
ravi_id=ledger.add_user(u1)

c1=Category("Food",3000)
food_id=ledger.add_category(ravi_id,c1)

t1=Transaction("2026-12-26","Food",150,"Lunch")
ledger.add_transaction(ravi_id,food_id,t1)

t2=Transaction("2026-12-27","Food",3000,"Party Dinner")
ledger.add_transaction(ravi_id,food_id,t2)
