import mysql.connector

 
try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Akhiljoseph@098"
    )
    cursor = mydb.cursor()

    
    cursor.execute("CREATE DATABASE IF NOT EXISTS customer_db")

    
    cursor.execute("USE customer_db")

   
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        phone_number VARCHAR(15),
        email VARCHAR(100)
    )
    """)
except mysql.connector.Error as e:
    print(f"Error creating database or table: {e}")



conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Akhiljoseph@098",
    database="customer_db"
)

cur = conn.cursor()



def add_customer(name, phone_number, email):
    sql = "INSERT INTO customers (name, phone_number, email) VALUES (%s, %s, %s)"
    cur.execute(sql, (name, phone_number, email))
    conn.commit()
    print(f"Customer {name} added successfully!")

def view_customers():
    cur.execute("SELECT * FROM customers")
    rows = cur.fetchall()
    print(rows)
    for row in rows:
        print(f"ID: {row[0]}, Name: {row[1]}, Phone: {row[2]}, Email: {row[3]}")

def update_customer(customer_id, name, phone_number, email):
    sql = "UPDATE customers SET name=%s, phone_number=%s, email=%s WHERE id=%s"
    cur.execute(sql, (name, phone_number, email, customer_id))
    conn.commit()
    print(f"Customer ID {customer_id} updated successfully!")

def delete_customer(customer_id):
    sql = "DELETE FROM customers WHERE id=%s"
    cur.execute(sql, (customer_id,))
    conn.commit()
    print(f"Customer ID {customer_id} deleted successfully!")



while True:
    print("--- Customer Details ---")
    print("1. Add Customer")
    print("2. View Customers")
    print("3. Update Customer")
    print("4. Delete Customer")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")
        add_customer(name, phone, email)

    elif choice == '2':
        view_customers()

    elif choice == '3':
        customer_id = int(input("Enter customer ID to update: "))
        name = input("Enter new name: ")
        phone = input("Enter new phone number: ")
        email = input("Enter new email: ")
        update_customer(customer_id, name, phone, email)

    elif choice == '4':
        customer_id = int(input("Enter customer ID to delete: "))
        delete_customer(customer_id)

    elif choice == '5':
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")

cur.close()
conn.close()

