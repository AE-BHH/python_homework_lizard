import sqlite3


# TASK 1: Create a New SQLite Database
def create_db():

    try:

        with sqlite3.connect("../db/magazines.db") as conn:
            conn.execute("PRAGMA foreign_keys = 1")
            cursor = conn.cursor()

            # Task 2: Define Database Structure

            cursor.execute(
                """
                        CREATE TABLE IF NOT EXISTS Publishers (
                            publisher_id INTEGER PRIMARY KEY AUTOINCREMENT, 
                            publisher_name TEXT NOT NULL UNIQUE 
                        )
                        """
            )
            print("Publisher table created.")
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS Magazines (
                    magazine_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    magazine_name TEXT NOT NULL UNIQUE,
                    publisher_id INTEGER NOT NULL,
                    FOREIGN KEY (publisher_id) REFERENCES Publishers (publisher_id)
                )
                """
            )
            print("Mazines table created.")
            cursor.execute(
                """
                           CREATE TABLE IF NOT EXISTS Subscribers (
                               subscriber_id INTEGER PRIMARY KEY AUTOINCREMENT,
                               subscriber_name TEXT NOT NULL,
                               subscriber_address TEXT NOT NULL
                           )
                           """
            )
            print("Subscribers table created.")
            cursor.execute(
                """
                           CREATE TABLE IF NOT EXISTS Subscriptions (
                               subscription_id INTEGER PRIMARY KEY AUTOINCREMENT,
                               subscriber_id INTEGER NOT NULL,
                               magazine_id INTEGER NOT NULL,
                               expiration_date TEXT NOT NULL,
                               FOREIGN KEY (subscriber_id) REFERENCES Subscribers (subscriber_id),
                               FOREIGN KEY (magazine_id) REFERENCES Magazines (magazine_id)
                           )
                           """
            )
            print("Subscription table created.")
            return conn

    except sqlite3.Error as e:
        print(f"Something went wrong! {e}")
        return None


# Task 3: Populate Tables with Data


def add_publisher(cursor, name):
    try:
        cursor.execute(
            "SELECT publisher_id FROM Publishers WHERE publisher_name = ?", (name,)
        )
        exists = cursor.fetchone()

        if exists:
            print(f"{name} already exists with ID {exists[0]}")
            return exists[0]
        else:
            cursor.execute(
                "INSERT INTO Publishers ( publisher_name) VALUES (?)", (name,)
            )
        return cursor.lastrowid

    except sqlite3.IntegrityError as e:
        print(f"Error occurred while adding new publisher: {e}")
        return None


def add_magazine(cursor, name, publisher_id):
    try:
        cursor.execute(
            "SELECT magazine_id FROM Magazines WHERE magazine_name = ?", (name,)
        )
        exists = cursor.fetchone()

        if exists:
            print(f"Magazine {name} already exists with ID {exists[0]}")
            return exists[0]
        else:
            cursor.execute(
                "INSERT INTO Magazines (magazine_name, publisher_id) VALUES (?,?)",
                (name, publisher_id),
            )
        return cursor.lastrowid

    except sqlite3.IntegrityError as e:
        print(f"Error occurred while adding new magazine: {e}")
        return None


def add_subscriber(cursor, name, address):
    try:
        cursor.execute(
            "SELECT subscriber_id FROM Subscribers WHERE subscriber_name = ? AND subscriber_address = ?",
            (name, address),
        )
        exists = cursor.fetchone()

        if exists:
            print(f"Subscriber {name} with address {address} already exists.")
            return exists[0]
        else:
            cursor.execute(
                "INSERT INTO Subscribers (subscriber_name, subscriber_address) VALUES (?,?)",
                (name, address),
            )
        return cursor.lastrowid

    except sqlite3.IntegrityError as e:
        print(f"Error occurred while adding new subscriber: {e}")
        return None


def add_subscription(cursor, subscriber_id, magazine_id, expiration_date):
    try:
        cursor.execute(
            "SELECT subscription_id FROM Subscriptions WHERE subscriber_id = ? AND magazine_id = ?",
            (subscriber_id, magazine_id),
        )
        exists = cursor.fetchone()

        if exists:
            print("Subscription already exists.")
            return exists[0]
        else:
            cursor.execute(
                "INSERT INTO Subscriptions (subscriber_id, magazine_id, expiration_date) VALUES (?,?,?)",
                (subscriber_id, magazine_id, expiration_date),
            )
        return cursor.lastrowid

    except sqlite3.IntegrityError as e:
        print(f"Error occurred while adding new subscription: {e}")
        return None


def populate_db(conn):
    try:
        cursor = conn.cursor()

        pub1 = add_publisher(cursor, "Monday")
        pub2 = add_publisher(cursor, "Golden Sport")
        pub3 = add_publisher(cursor, "Country")

        mag1 = add_magazine(cursor, "Early Bird", pub3)
        mag2 = add_magazine(cursor, "Weekend", pub2)
        mag3 = add_magazine(cursor, "Heaven", pub1)
        mag4 = add_magazine(cursor, "Heaven", pub2)
        mag5 = add_magazine(cursor, "Heaven", pub2)

        sub1 = add_subscriber(cursor, "Mary Kin", "123 Sun Rd, UT")
        sub2 = add_subscriber(cursor, "John Kin", "123 Sun Rd, UT")
        sub3 = add_subscriber(cursor, "Sarah Smith", "500 Greenroad Dr, CA")
        sub1 = add_subscriber(cursor, "Chin Hoo", "444 Sun Road Dr, VA")
        sub3 = add_subscriber(cursor, "Nicole Gonzales", "300 S 500 N, Apt 4, PA")

        add_subscription(cursor, sub1, mag1, "2026-01-30")
        add_subscription(cursor, sub3, mag2, "2026-02-10")
        add_subscription(cursor, sub2, mag3, "2026-02-30")
        add_subscription(cursor, sub1, mag1, "2026-06-20")
        add_subscription(cursor, sub3, mag4, "2026-03-20")
        add_subscription(cursor, sub2, mag5, "2026-08-25")

        conn.commit()
        print("Database populated successfully!")
    except sqlite3.IntegrityError as e:
        print(f"Something went wrong: {e}")


# Task 4: Write SQL Queries


def fetch_data(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Subscribers")
    result = cursor.fetchall()
    for row in result:
        print(row)

    cursor.execute("SELECT * FROM Magazines ORDER BY magazine_name")
    magazines = cursor.fetchall()
    for magazine in magazines:
        print(magazine)

    cursor.execute(
        "SELECT m.magazine_id, m.magazine_name, p.publisher_name FROM Magazines m JOIN Publishers p ON m.publisher_id = p.publisher_id WHERE p.publisher_name = 'Golden Sport'"
    )
    publisher = cursor.fetchall()
    for row in publisher:
        print(row)


conn = create_db()
if conn:
    try:
        populate_db(conn)
        fetch_data(conn)
        conn.close()
        print("Data connection closed.")
    except sqlite3.Error as e:
        print(f"An error occurred during populating data: {e}")
        conn.close()
