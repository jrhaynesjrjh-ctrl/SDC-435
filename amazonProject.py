# Jonathan Haynes
# SDC 435 4.5 - Amazon Project
# 11/30/2026
#
# Purpose:
# Import Amazon review data into Neo4j and perform CRUD
# operations through a menu-driven application.

import json
from neo4j import GraphDatabase

URI = "neo4j://localhost:7687"
AUTH = ("neo4j", "Password1")

print("Connecting to local Neo4j database...")

driver = GraphDatabase.driver(URI, auth=AUTH)
session = driver.session()

def import_data():

    print("Importing data from file...")

    categories = set()
    reviewers = set()

    for line in open("dataset_en_dev.json", "r", encoding="utf-8"):

        data = json.loads(line)

        product_id = data.get("product_id", "")
        category = data.get("product_category", "")
        reviewer = data.get("reviewer_id", "")
        title = data.get("review_title", "")
        content = data.get("review_body", "")
        stars = data.get("star_rating", 0)

        categories.add(category)
        reviewers.add(reviewer)

        session.run(
            "CREATE (:Product {name:$name})",
            name=product_id
        )

        session.run(
            """
            CREATE (:Review{
            title:$title,
            content:$content,
            stars:$stars
            })
            """,
            title=title,
            content=content,
            stars=stars
        )

    print("Creating Category nodes...")

    for category in categories:
        session.run(
            "CREATE (:Category {name:$name})",
            name=category
        )

    print("Creating Reviewer nodes...")

    for reviewer in reviewers:
        session.run(
            "CREATE (:Reviewer {name:$name})",
            name=reviewer
        )

# Create Product -> Category relationship
def create_product_category_relationship():

    product = input("Enter the name of the Product to connect:\n")
    category = input("Enter the name of the Category to connect:\n")
    relationship = input("Enter the name of the Relationship:\n")

    query = f"""
    MATCH (p:Product {{name:$product}})
    MATCH (c:Category {{name:$category}})
    CREATE (p)-[r:{relationship}]->(c)
    """

    session.run(query,
                product=product,
                category=category)

    print("\nRelationship Created!")


# Create Product -> Review relationship
def create_product_review_relationship():

    product = input("Enter the name of the Product to connect:\n")
    review_title = input("Enter the title of the Review to connect:\n")
    relationship = input("Enter the name of the Relationship:\n")

    query = f"""
    MATCH (p:Product {{name:$product}})
    MATCH (r:Review {{title:$review}})
    CREATE (p)-[x:{relationship}]->(r)
    """

    session.run(query,
                product=product,
                review=review_title)

    print("\nRelationship Created!")


def create_node():

    print("\nWhat kind of node do you want to create?")
    print("1. Category")
    print("2. Product")
    print("3. Review")
    print("4. Reviewer")

    choice = input()

    if choice == "1":

        name = input(
            "\nEnter the name of the new category:\n"
        )

        session.run(
            "CREATE (:Category {name:$name})",
            name=name
        )

    elif choice == "2":

        name = input(
            "\nEnter the name of the new product:\n"
        )

        session.run(
            "CREATE (:Product {name:$name})",
            name=name
        )

    elif choice == "3":

        title = input("Review title:\n")
        content = input("Review content:\n")
        stars = input("Stars:\n")

        session.run(
            """
            CREATE (:Review{
            title:$title,
            content:$content,
            stars:$stars
            })
            """,
            title=title,
            content=content,
            stars=stars
        )

    elif choice == "4":

        name = input(
            "\nEnter the name of the reviewer:\n"
        )

        session.run(
            "CREATE (:Reviewer {name:$name})",
            name=name
        )

    print("\nNode Created!")
def count_products_per_category():

    category = input(
        "\nEnter the name of the category to count the products of:\n"
    )

    result = session.run("""
        MATCH (:Product)-[]->(c:Category)
        WHERE c.name = $category
        RETURN COUNT(*) AS total
    """, category=category)

    total = result.single()["total"]

    print(f"{category} has [{total}] products!")


def count_reviews_per_reviewer():

    reviewer = input(
        "\nEnter the name of the reviewer to count the reviews of:\n"
    )

    result = session.run("""
        MATCH (r:Reviewer)-[]->(:Review)
        WHERE r.name = $reviewer
        RETURN COUNT(*) AS total
    """, reviewer=reviewer)

    total = result.single()["total"]

    print(f"{reviewer} has written [{total}] reviews!")


def delete_category():

    category = input(
        "\nEnter the name of the category to remove:\n"
    )

    session.run("""
        MATCH (c:Category {name:$category})
        DETACH DELETE c
    """, category=category)

    print(f"{category} removed.")



def delete_all_relationships():

    session.run("""
        MATCH ()-[r]-()
        DELETE r
    """)

    print("All relationships removed.")


def delete_all_nodes():

    session.run("""
        MATCH (n)
        DETACH DELETE n
    """)

    print("All nodes removed.")


def create_relationship():

    print("\nWhat kind of relationship do you want to create?")
    print("1. Product to Category")
    print("2. Product to Review")

    choice = input()

    if choice == "1":
        create_product_category_relationship()

    elif choice == "2":
        create_product_review_relationship()


# Import the dataset when program starts
import_data()

# Main menu loop
while True:

    print("\nType in a number and press enter to execute the menu option.")
    print("1. Create a new node")
    print("2. Create a new relationship")
    print("3. Count Products per Category")
    print("4. Count Reviews per Reviewer")
    print("5. Delete a category")
    print("6. Delete all relationships")
    print("7. Delete all nodes")
    print("8. Exit the program")

    selection = input()

    if selection == "1":
        create_node()

    elif selection == "2":
        create_relationship()

    elif selection == "3":
        count_products_per_category()

    elif selection == "4":
        count_reviews_per_reviewer()

    elif selection == "5":
        delete_category()

    elif selection == "6":
        delete_all_relationships()

    elif selection == "7":
        delete_all_nodes()

    elif selection == "8":
        print("Exiting program.")
        break

    else:
        print("Invalid selection.")

session.close()
driver.close()


