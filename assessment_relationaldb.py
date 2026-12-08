
# Name: Jonathan Haynes
# Student ID: jonhay2001
# Assignment: Relational Database Assessment
# Date: 12/08/2026
# Purpose:
# Create and manage an SQLite relational database using CRUD operations.

import sqlite3
import json
import os

print("Starting EN_ReviewData Database Application...")

db = sqlite3.connect("EN_ReviewData.db")
cursor = db.cursor()

print("Database Connected.")

# ****************************************
# LOAD JSON DATA
# ****************************************

jsonData = []

with open("dataset_en_dev.json", "r") as file:
    for line in file:
        jsonData.append(json.loads(line))

print("JSON data loaded.")
print("Records found:", len(jsonData))

# ****************************************
# CREATE TABLES
# ****************************************

print("\nCreating Tables...")

# Reviewers Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Reviewers(
    reviewer_id TEXT PRIMARY KEY
)
""")

# Categories Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Categories(
    product_category TEXT PRIMARY KEY
)
""")

# Products Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Products(
    product_id TEXT PRIMARY KEY,
    product_category TEXT,
    FOREIGN KEY(product_category)
        REFERENCES Categories(product_category)
)
""")

# Reviews Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Reviews(
    review_id TEXT PRIMARY KEY,
    product_id TEXT,
    reviewer_id TEXT,
    stars INTEGER,
    review_body TEXT,
    review_title TEXT,
    FOREIGN KEY(product_id)
        REFERENCES Products(product_id),
    FOREIGN KEY(reviewer_id)
        REFERENCES Reviewers(reviewer_id)
)
""")

db.commit()

print("Tables Created.")

# ****************************************
# INSERT DATA INTO TABLES
# ****************************************

print("Loading data into tables...")

for review in jsonData:

    # Add reviewer
    cursor.execute(
        "INSERT OR IGNORE INTO Reviewers VALUES (?)",
        (review["reviewer_id"],)
    )

    # Add category
    cursor.execute(
        "INSERT OR IGNORE INTO Categories VALUES (?)",
        (review["product_category"],)
    )

    # Add product
    cursor.execute(
        """
        INSERT OR IGNORE INTO Products
        VALUES (?,?)
        """,
        (
            review["product_id"],
            review["product_category"]
        )
    )

    # Add review
    cursor.execute(
        """
        INSERT OR IGNORE INTO Reviews
        VALUES (?,?,?,?,?,?)
        """,
        (
            review["review_id"],
            review["product_id"],
            review["reviewer_id"],
            review["stars"],
            review["review_body"],
            review["review_title"]
        )
    )

db.commit()

print("Data Loaded Successfully.")

# ****************************************
# DISPLAY CATEGORIES BY MINIMUM PRODUCTS
# ****************************************

def display_categories():

    minimum = int(
        input("\nEnter minimum number of products: ")
    )

    query = """
    SELECT product_category,
           COUNT(product_id)
    FROM Products
    GROUP BY product_category
    HAVING COUNT(product_id) >= ?
    """

    results = cursor.execute(query, (minimum,))

    print("\nCategories Meeting Criteria:")

    for row in results:
        print(row)

# ****************************************
# RUN USER SELECT QUERY
# ****************************************

def run_select():

    print("\nEnter a SQL SELECT statement:")

    query = input("SQL: ")

    if not query.lower().startswith("select"):
        print("Only SELECT statements are allowed.")
        return

    try:

        results = cursor.execute(query)

        for row in results:
            print(row)

    except Exception as error:
        print("Error:", error)

# ****************************************
# INSERT A ROW
# ****************************************

def insert_row():

    print("\nInsert Into Reviewers Table")

    reviewer_id = input("Enter reviewer ID: ")

    try:

        cursor.execute(
            "INSERT INTO Reviewers VALUES (?)",
            (reviewer_id,)
        )

        db.commit()

        print("Record inserted successfully.")

    except Exception as error:

        print("Error:", error)


# ****************************************
# DELETE REVIEWS BY CATEGORY
# ****************************************

def delete_reviews_by_category():

    category = input(
        "\nEnter category to delete reviews from: "
    )

    query = """
    DELETE FROM Reviews
    WHERE product_id IN
    (
        SELECT product_id
        FROM Products
        WHERE product_category = ?
    )
    """

    cursor.execute(query, (category,))

    db.commit()

    print("Reviews deleted for category:", category)

# ****************************************
# DELETE ALL TABLES
# ****************************************

def delete_all_tables():

    confirm = input(
        "\nDelete ALL tables? (yes/no): "
    )

    if confirm.lower() == "yes":

        cursor.execute("DROP TABLE IF EXISTS Reviews")
        cursor.execute("DROP TABLE IF EXISTS Products")
        cursor.execute("DROP TABLE IF EXISTS Categories")
        cursor.execute("DROP TABLE IF EXISTS Reviewers")

        db.commit()

        print("All tables deleted.")

    else:

        print("Operation cancelled.")
        
# ****************************************
# MENU
# ****************************************

while True:

    print("\n===== MENU =====")
    print("1. Display Categories")
    print("2. Run SELECT Query")
    print("3. Insert Reviewer")
    print("4. Delete Reviews By Category")
    print("5. Delete All Tables")
    print("6. Exit")

    choice = input("Enter selection: ")

    if choice == "1":
        display_categories()

    elif choice == "2":
        run_select()

    elif choice == "3":
        insert_row()

    elif choice == "4":
        delete_reviews_by_category()

    elif choice == "5":
        delete_all_tables()

    elif choice == "6":
        break

    else:
        print("Invalid selection.")


        
