
# Name: Jonathan Haynes
# Student ID: jonhay2001
# Final Exam - Option 1: MongoDB Document Database
# Date: 12/08/2026
# Purpose:
# Create a menu-driven MongoDB application that performs CRUD
# operations on Amazon review data.

from pymongo import MongoClient

print("Connecting to MongoDB...")

client = MongoClient("mongodb://localhost:27017/")

db = client["Amazon_EN_Reviews"]

reviewCollection = db["ReviewData"]
productCollection = db["ProductData"]

print("Connected Successfully.")

# ****************************************
# LOAD PRODUCTDATA COLLECTION
# ****************************************

print("Loading ProductData collection...")

products = reviewCollection.distinct("product_id")

for product in products:

    review = reviewCollection.find_one(
        {"product_id": product}
    )

    productCollection.update_one(
        {"product_id": product},
        {
            "$set":
            {
                "product_id": product,
                "product_category":
                review["product_category"]
            }
        },
        upsert=True
    )

print("ProductData loaded.")


# ****************************************
# DISPLAY DISTINCT CATEGORIES
# ****************************************

def display_categories():

    categories = productCollection.distinct(
        "product_category"
    )

    print("\nProduct Categories:\n")

    for category in sorted(categories):
        print(category)


# ****************************************
# FIND REVIEW BY REVIEW ID
# ****************************************

def find_review():

    review_id = input(
        "\nEnter Review ID: "
    )

    review = reviewCollection.find_one(
        {"review_id": review_id}
    )

    if review:

        print("\nReview Found:\n")

        print("Review ID:", review.get("review_id"))
        print("Product ID:", review.get("product_id"))
        print("Reviewer ID:", review.get("reviewer_id"))
        print("Stars:", review.get("stars"))
        print("Title:", review.get("review_title"))

    else:

        print("Review not found.")
# ****************************************
# COUNT 4 AND 5 STAR REVIEWS
# ****************************************

def count_good_reviews():

    category = input(
        "\nEnter Product Category: "
    )

    count = reviewCollection.count_documents(
        {
            "product_category": category,
            "stars": {"$in": ["4", "5"]}
        }
    )

    print(
        "\n4 and 5 Star Reviews:",
        count
    )


# ****************************************
# COUNT 1 AND 2 STAR REVIEWS
# ****************************************

def count_bad_reviews():

    category = input(
        "\nEnter Product Category: "
    )

    count = reviewCollection.count_documents(
        {
            "product_category": category,
            "stars": {"$in": ["1", "2"]}
        }
    )

    print(
        "\n1 and 2 Star Reviews:",
        count
    )


# ****************************************
# SEARCH TITLES USING REGEX
# ****************************************

def search_title():

    word = input(
        "\nEnter word to find in title: "
    )

    results = reviewCollection.find(
        {
            "review_title":
            {
                "$regex": word,
                "$options": "i"
            }
        }
    )

    print("\nResults:\n")

    for review in results:

        print(
            review["review_id"],
            "-",
            review["review_title"]
        )


# ****************************************
# SEARCH BODY USING REGEX
# ****************************************

def search_body():

    word = input(
        "\nEnter word to find in body: "
    )

    results = reviewCollection.find(
        {
            "review_body":
            {
                "$regex": word,
                "$options": "i"
            }
        }
    )

    print("\nResults:\n")

    for review in results:

        print(
            review["review_id"]
        )

def insert_review():

    review_id = input("Review ID: ")
    product_id = input("Product ID: ")
    reviewer_id = input("Reviewer ID: ")
    stars = int(input("Stars: "))
    title = input("Review Title: ")
    body = input("Review Body: ")
    category = input("Product Category: ")

    reviewCollection.insert_one({
        "review_id": review_id,
        "product_id": product_id,
        "reviewer_id": reviewer_id,
        "stars": stars,
        "review_title": title,
        "review_body": body,
        "product_category": category
    })

    print("Review inserted.")
def insert_product():

    product_id = input("Product ID: ")
    category = input("Product Category: ")

    productCollection.insert_one({
        "product_id": product_id,
        "product_category": category
    })

    print("Product inserted.")

def delete_review():

    review_id = input(
        "\nEnter Review ID to delete: "
    )

    result = reviewCollection.delete_one(
        {"review_id": review_id}
    )

    print(
        result.deleted_count,
        "review deleted."
    )

def delete_collections():

    confirm = input(
        "\nDelete both collections? (yes/no): "
    )

    if confirm.lower() == "yes":

        reviewCollection.drop()
        productCollection.drop()

        print("Collections removed.")

    else:

        print("Operation cancelled.")



# ****************************************
# MENU
# ****************************************

while True:

    print("\n===== AMAZON EN REVIEWS =====")
    print("1. Display Categories")
    print("2. Find Review")
    print("3. Count 4-5 Star Reviews")
    print("4. Count 1-2 Star Reviews")
    print("5. Search Title")
    print("6. Search Body")
    print("7. Insert Review")
    print("8. Insert Product")
    print("9. Delete Review")
    print("10. Delete Collections")
    print("11. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        display_categories()

    elif choice == "2":
        find_review()

    elif choice == "3":
        count_good_reviews()

    elif choice == "4":
        count_bad_reviews()

    elif choice == "5":
        search_title()

    elif choice == "6":
        search_body()

    elif choice == "7":
        insert_review()

    elif choice == "8":
        insert_product()

    elif choice == "9":
        delete_review()

    elif choice == "10":
        delete_collections()

    elif choice == "11":
        break

    else:
        print("Invalid selection.")
        
        print("Goodbye.")

client.close()
