import csv
from connect import get_connection

def insert_from_csv():
    conn = get_connection()
    cur = conn.cursor()

    with open('contacts.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                cur.execute(
                    "INSERT INTO phonebook (username, phone) VALUES (%s, %s)",
                    (row['username'], row['phone'])
                )
            except:
                print(f"Skipping duplicate: {row['username']}")

    conn.commit()
    cur.close()
    conn.close()
    print("CSV data inserted")


def insert_from_console():
    username = input("Enter name: ")
    phone = input("Enter phone: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO phonebook (username, phone) VALUES (%s, %s)",
        (username, phone)
    )

    conn.commit()
    cur.close()
    conn.close()
    print("Contact added")


def update_contact():
    username = input("Enter username to update: ")
    new_name = input("New name (or press enter to skip): ")
    new_phone = input("New phone (or press enter to skip): ")

    conn = get_connection()
    cur = conn.cursor()

    if new_name:
        cur.execute(
            "UPDATE phonebook SET username=%s WHERE username=%s",
            (new_name, username)
        )

    if new_phone:
        cur.execute(
            "UPDATE phonebook SET phone=%s WHERE username=%s",
            (new_phone, username)
        )

    conn.commit()
    cur.close()
    conn.close()
    print("Updated")


def query_contacts():
    print("1 - by name")
    print("2 - by phone prefix")
    choice = input("Choose: ")

    conn = get_connection()
    cur = conn.cursor()

    if choice == "1":
        name = input("Enter name: ")
        cur.execute(
            "SELECT * FROM phonebook WHERE username=%s",
            (name,)
        )

    elif choice == "2":
        prefix = input("Enter prefix: ")
        cur.execute(
            "SELECT * FROM phonebook WHERE phone LIKE %s",
            (prefix + '%',)
        )

    rows = cur.fetchall()

    for row in rows:
        print(row)

    cur.close()
    conn.close()


def delete_contact():
    print("1 - by username")
    print("2 - by phone")
    choice = input("Choose: ")

    conn = get_connection()
    cur = conn.cursor()

    if choice == "1":
        username = input("Enter username: ")
        cur.execute(
            "DELETE FROM phonebook WHERE username=%s",
            (username,)
        )

    elif choice == "2":
        phone = input("Enter phone: ")
        cur.execute(
            "DELETE FROM phonebook WHERE phone=%s",
            (phone,)
        )

    conn.commit()
    cur.close()
    conn.close()
    print("Deleted")


def menu():
    while True:
        print("\n1.Insert CSV")
        print("2.Insert console")
        print("3.Update")
        print("4.Query")
        print("5.Delete")
        print("0.Exit")

        choice = input("Choose: ")

        if choice == "1":
            insert_from_csv()
        elif choice == "2":
            insert_from_console()
        elif choice == "3":
            update_contact()
        elif choice == "4":
            query_contacts()
        elif choice == "5":
            delete_contact()
        elif choice == "0":
            break


if __name__ == "__main__":
    menu()