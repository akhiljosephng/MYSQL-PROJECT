import mysql.connector

# Connect and create database/table if not exists
try:
    mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Akhiljoseph@098"
)
    cursor = mydb.cursor()

    # Create database if not exists
    cursor.execute("CREATE DATABASE IF NOT EXISTS contact_book")

    # Use the database
    cursor.execute("USE contact_book")

    # Create table if not exists
    cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    phone_number VARCHAR(15)
)
""")
except mysql.connector.Error as e:
    print(f"Error creating database or table: {e}")

# --- Step 2: Connect to database for CRUD operations ---
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Akhiljoseph@098",
    database="contact_book"
)

cur = conn.cursor()

# -----CURD FUNCTION-----

def add_contact(name, phone_number):
    sql = "INSERT INTO contacts (name, phone_number) VALUES (%s, %s)"
    cur.execute(sql, (name, phone_number))
    conn.commit()
    print(f"Contact {name} added successfully!")

def view_contacts():
    cur.execute("SELECT * FROM contacts")
    rows = cur.fetchall()
    print(rows)
    for row in rows:
        print(f"ID: {row[0]}, Name: {row[1]}, Phone: {row[2]}")

def update_contact(contact_id, name, phone_number):
    sql = "UPDATE contacts SET name=%s, phone_number=%s WHERE id=%s"
    cur.execute(sql, (name, phone_number, contact_id))
    conn.commit()
    print(f"Contact ID {contact_id} updated successfully!")

def delete_contact(contact_id):
    sql = "DELETE FROM contacts WHERE id=%s"
    cur.execute(sql, (contact_id,))
    conn.commit()


# ------MENU DRIVEN PROGRAM-------

while True:
    print("--- Contact Book ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        add_contact(name, phone)
    
    elif choice == '2':
        view_contacts()
    
    elif choice == '3':
        contact_id = int(input("Enter contact ID to update: "))
        name = input("Enter new name: ")
        phone = input("Enter new phone number: ")
        update_contact(contact_id, name, phone)
    elif choice == '4':
        contact_id = int(input("Enter contact ID to delete: "))
        delete_contact(contact_id)
    elif choice == '5':
        print("Exiting...")
        break
else:
    print("Invalid choice. Try again.")

# Close connections
cur.close()
conn.close()


# do a inventary details same as this------