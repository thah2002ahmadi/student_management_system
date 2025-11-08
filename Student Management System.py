# student_management.py

import sqlite3

DB_NAME = "students.db"

def create_table():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            major TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_student(name, age, major):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO students (name, age, major) VALUES (?, ?, ?)", (name, age, major))
    conn.commit()
    conn.close()
    print("✅ دانشجو اضافه شد.")

def show_students():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM students")
    data = c.fetchall()
    conn.close()

    print("\n📋 لیست دانشجویان:")
    for row in data:
        print(f"ID: {row[0]}, نام: {row[1]}, سن: {row[2]}, رشته: {row[3]}")

def delete_student(student_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()
    print("🗑️ دانشجو حذف شد.")

def main():
    create_table()
    while True:
        print("\n--- سیستم مدیریت دانشجو ---")
        print("1️⃣ افزودن دانشجو")
        print("2️⃣ نمایش دانشجویان")
        print("3️⃣ حذف دانشجو")
        print("4️⃣ خروج")

        choice = input("انتخاب کن: ")

        if choice == "1":
            name = input("نام دانشجو: ")
            age = int(input("سن: "))
            major = input("رشته: ")
            add_student(name, age, major)
        elif choice == "2":
            show_students()
        elif choice == "3":
            sid = int(input("شناسه دانشجو برای حذف: "))
            delete_student(sid)
        elif choice == "4":
            print("👋 خداحافظ!")
            break
        else:
            print("ورودی نامعتبر است!")

if __name__ == "__main__":
    main()
