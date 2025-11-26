import datetime
from zoneinfo import ZoneInfo

logs = []
id_owner = {}
admin_pass = "1234"

def now():
    return datetime.datetime.now(ZoneInfo("Asia/Manila")).strftime("%m-%d %I:%M:%p")

def log_time(action):
    emp = input("Enter Employee ID: ").strip()

    # Check for exactly 8 digits
    if not (emp.isdigit() and len(emp) == 8):
        print("Invalid ID!")
        return

    name = input("Enter Name: ").strip()
    if not name or not name.replace(" ", "").isalpha():
        print("Invalid Name!")
        return

    if emp in id_owner and id_owner[emp] != name:
        print("ID already used by someone else!")
        return

    id_owner[emp] = name
    time = now()
    logs.append([emp, name, action, time])
    print(f"{name} logged {action} at {time}")

def admin_menu():
    pw = input("Enter Admin Password: ").strip()
    if pw != admin_pass:
        print("Access Denied!")
        return

    choice = input("1.View Logs  2.Summary Report: ")

    if choice == "1":
        if not logs:
            print("No attendance logs yet.")
        else:
            for e, n, a, t in logs:
                print(f"ID:{e} | Name:{n} | {a} | {t}")

    elif choice == "2":
        summary = {}
        for _, n, _, _ in logs:
            summary[n] = summary.get(n, 0) + 1

        for name, count in summary.items():
            print(f"{name}: {count} total logs")

while True:
    print("\nEmployee Time Log System")
    menu = input("1.Time-In  2.Time-Out  3.Admin  4.Exit\nChoice: ")

    if menu == "1":
        log_time("Time-In")
    elif menu == "2":
        log_time("Time-Out")
    elif menu == "3":
        admin_menu()
    elif menu == "4":
        break
    else:
        print("Invalid choice.")