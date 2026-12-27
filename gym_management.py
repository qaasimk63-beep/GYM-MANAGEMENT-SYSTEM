class Trainer:
    def __init__(self, name, specialization, phone="", email=""):
        self.name = name
        self.specialization = specialization
        self.phone = phone
        self.email = email


trainers = []
members = []
attendance_records = []


def add_trainer():
    name = input("Trainer name: ").strip()
    specialization = input("Specialization: ").strip()
    phone = input("Phone (optional): ").strip()
    email = input("Email (optional): ").strip()

    if not name or not specialization:
        print("Trainer name and specialization are required.")
        return

    trainers.append(Trainer(name, specialization, phone, email))
    print("Trainer added.")


def view_trainers():
    if not trainers:
        print("No trainers found.")
        return

    for number, trainer in enumerate(trainers, start=1):
        print(
            f"{number}. {trainer.name} | {trainer.specialization} | "
            f"Phone: {trainer.phone or '-'} | Email: {trainer.email or '-'}"
        )


def search_trainer():
    search_text = input("Enter trainer name or specialization: ").strip().lower()
    found = False

    for trainer in trainers:
        if (
            search_text in trainer.name.lower()
            or search_text in trainer.specialization.lower()
        ):
            print(f"{trainer.name} | {trainer.specialization}")
            found = True

    if not found:
        print("No matching trainer found.")


def add_member():
    member_id = input("Member ID: ").strip()
    name = input("Member name: ").strip()

    if not member_id or not name:
        print("Member ID and name are required.")
        return

    for member in members:
        if member["id"] == member_id:
            print("That member ID already exists.")
            return

    members.append({"id": member_id, "name": name})
    print("Member added.")


def mark_attendance():
    member_id = input("Member ID: ").strip()
    member_name = ""

    for member in members:
        if member["id"] == member_id:
            member_name = member["name"]
            break

    if not member_name:
        print("Member ID not found. Add the member before marking attendance.")
        return

    attendance_date = input("Date (or press Enter for Today): ").strip()
    if not attendance_date:
        attendance_date = "Today"

    for record in attendance_records:
        if record["id"] == member_id and record["date"] == attendance_date:
            print("Attendance is already recorded for this member on that date.")
            return

    attendance_records.append(
        {"id": member_id, "name": member_name, "date": attendance_date}
    )
    print(f"Attendance marked for {member_name}.")


def view_attendance():
    if not attendance_records:
        print("No attendance records found.")
        return

    for record in attendance_records:
        print(f"{record['date']} | {record['id']} | {record['name']}")


def main():
    while True:
        print(
            "\n--- Gym Management ---\n"
            "1. Add trainer\n"
            "2. View all trainers\n"
            "3. Search trainer\n"
            "4. Add member\n"
            "5. Mark member attendance\n"
            "6. View attendance records\n"
            "0. Exit"
        )
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_trainer()
        elif choice == "2":
            view_trainers()
        elif choice == "3":
            search_trainer()
        elif choice == "4":
            add_member()
        elif choice == "5":
            mark_attendance()
        elif choice == "6":
            view_attendance()
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Please choose a listed option.")


if __name__ == "__main__":
    main()
