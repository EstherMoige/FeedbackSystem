import sqlite3
from datetime import datetime

# Database setup
DB_NAME = "feedback.db"

def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            member_name TEXT,
            category TEXT,
            feedback TEXT
        )
    """)
    conn.commit()
    conn.close()

# Add new feedback
def add_feedback(name, category, feedback):
    today = datetime.today().strftime("%Y-%m-%d")
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO feedback (date, member_name, category, feedback)
        VALUES (?, ?, ?, ?)
    """, (today, name, category, feedback))
    conn.commit()
    conn.close()
    print("✅ Feedback added successfully!\n")

# View all feedback
def view_all_feedback():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT date, member_name, category, feedback FROM feedback")
    rows = cursor.fetchall()
    conn.close()

    if rows:
        print("\n📋 All Feedback Records:")
        print("Date | Member Name | Category | Feedback")
        for row in rows:
            print(" | ".join(row))
    else:
        print("⚠️ No feedback records found.\n")

# View feedback filtered by category
def view_by_category(category):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT date, member_name, feedback FROM feedback WHERE category = ?", (category,))
    rows = cursor.fetchall()
    conn.close()

    if rows:
        print(f"\n📋 Feedback in category: {category}")
        for row in rows:
            print(" | ".join(row))
    else:
        print("⚠️ No feedback found in this category.\n")

# Menu
def menu():
    create_table()
    while True:
        print("\n--- Digital Member Feedback System (DB Version) ---")
        print("1. Add Feedback")
        print("2. View All Feedback")
        print("3. View Feedback by Category")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter Member Name: ")
            print("Categories: Complaint, Suggestion, Compliment")
            category = input("Enter Category: ")
            feedback = input("Enter Feedback: ")
            add_feedback(name, category, feedback)
        elif choice == "2":
            view_all_feedback()
        elif choice == "3":
            category = input("Enter category to filter by: ")
            view_by_category(category)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("❌ Invalid choice, try again.\n")

# Run program
if __name__ == "__main__":
    menu()
    
