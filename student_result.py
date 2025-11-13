# Student Result Management System
# Author: Sachin Saini

import json
import os

DATA_FILE = "students.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_student(data):
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = float(input("Enter marks (0-100): "))
    data[roll] = {"name": name, "marks": marks}
    save_data(data)
    print("Student record added successfully!")

def show_students(data):
    if not data:
        print("No records found.")
        return
    for roll, info in data.items():
        print(f"Roll: {roll} | Name: {info['name']} | Marks: {info['marks']}")

def search_student(data):
    roll = input("Enter roll number to search: ")
    if roll in data:
        info = data[roll]
        print(f"Name: {info['name']}, Marks: {info['marks']}")
    else:
        print("Student not found!")

def delete_student(data):
    roll = input("Enter roll number to delete: ")
    if roll in data:
        del data[roll]
        save_data(data)
        print("Record deleted.")
    else:
        print("Roll number not found.")

def main():
    data = load_data()
    while True:
        print("\n--- Student Result Management ---")
        print("1. Add Student")
        print("2. Show All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            add_student(data)
        elif choice == "2":
            show_students(data)
        elif choice == "3":
            search_student(data)
        elif choice == "4":
            delete_student(data)
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
