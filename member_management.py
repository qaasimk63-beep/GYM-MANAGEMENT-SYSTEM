

from abc import ABC, abstractmethod


class Member(ABC):
    

    def __init__(self, member_id, name, age, phone, monthly_rate):
        self.__member_id = member_id
        self.__name = name
        self.__age = age
        self.__phone = phone
        self.__monthly_rate = monthly_rate

    @property
    def member_id(self):
        return self.__member_id

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = value

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if value < 1:
            raise ValueError("Age must be greater than zero.")
        self.__age = value

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value):
        self.__phone = value

    @property
    def monthly_rate(self):
        return self.__monthly_rate

    @monthly_rate.setter
    def monthly_rate(self, value):
        if value < 0:
            raise ValueError("Monthly rate cannot be negative.")
        self.__monthly_rate = value

    @property
    @abstractmethod
    def membership_type(self):
        pass

    @abstractmethod
    def calculate_fee(self):
        """Calculate the monthly fee; subclasses provide their own rules."""

    def __str__(self):
        return (
            f"ID: {self.member_id} | Name: {self.name} | Age: {self.age} | "
            f"Phone: {self.phone} | Plan: {self.membership_type} | "
            f"Monthly fee: ${self.calculate_fee():.2f}"
        )


class RegularMember(Member):
    @property
    def membership_type(self):
        return "Regular"

    def calculate_fee(self):
        return self.monthly_rate


class PremiumMember(Member):
    @property
    def membership_type(self):
        return "Premium"

    def calculate_fee(self):
        # Premium membership includes a 50% surcharge over the base monthly rate.
        return self.monthly_rate * 1.5


class MemberManager:
    """Stores and manages members for the current program session."""

    def __init__(self):
        self.__members = {}

    def add_member(self, member):
        if member.member_id in self.__members:
            raise ValueError(f"Member ID '{member.member_id}' already exists.")
        self.__members[member.member_id] = member

    def get_all_members(self):
        return list(self.__members.values())

    def search_member(self, query):
        query = query.strip().casefold()
        return [
            member
            for member in self.__members.values()
            if query in member.member_id.casefold() or query in member.name.casefold()
        ]

    def get_member(self, member_id):
        return self.__members.get(member_id.strip())

    def update_member(
        self,
        member_id,
        *,
        name,
        age,
        phone,
        monthly_rate,
    ):
        member = self.get_member(member_id)
        if member is None:
            return False
        member.name = name
        member.age = age
        member.phone = phone
        member.monthly_rate = monthly_rate
        return True

    def delete_member(self, member_id):
        return self.__members.pop(member_id.strip(), None) is not None


def _read_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def _read_int(prompt, minimum=1):
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
            print(f"Enter a number greater than or equal to {minimum}.")
        except ValueError:
            print("Enter a whole number.")


def _read_float(prompt, minimum=0.0):
    while True:
        try:
            value = float(input(prompt))
            if value >= minimum:
                return value
            print(f"Enter a number greater than or equal to {minimum}.")
        except ValueError:
            print("Enter a valid number.")


def _read_member_details():
    name = _read_nonempty("Name: ")
    age = _read_int("Age: ")
    phone = _read_nonempty("Phone: ")
    rate = _read_float("Base monthly rate: $")
    return name, age, phone, rate


def _print_members(members):
    if not members:
        print("No members found.")
        return
    for member in members:
        print(member)


def run():
    manager = MemberManager()
    actions = {
        "1": "Add member",
        "2": "View all members",
        "3": "Search members",
        "4": "Update member",
        "5": "Delete member",
        "6": "Exit",
    }

    while True:
        print("\n=== Gym Member Management ===")
        for key, label in actions.items():
            print(f"{key}. {label}")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                member_id = _read_nonempty("Member ID: ")
                name, age, phone, rate = _read_member_details()
                plan = input("Plan (R for Regular, P for Premium): ").strip().casefold()
                member_class = {"r": RegularMember, "p": PremiumMember}.get(plan)
                if member_class is None:
                    print("Choose R or P for the plan.")
                    continue
                manager.add_member(member_class(member_id, name, age, phone, rate))
                print("Member added successfully.")
            elif choice == "2":
                _print_members(manager.get_all_members())
            elif choice == "3":
                query = _read_nonempty("Search by member ID or name: ")
                _print_members(manager.search_member(query))
            elif choice == "4":
                member_id = _read_nonempty("Member ID to update: ")
                if manager.get_member(member_id) is None:
                    print("Member not found.")
                    continue
                name, age, phone, rate = _read_member_details()
                manager.update_member(
                    member_id, name=name, age=age, phone=phone, monthly_rate=rate
                )
                print("Member updated successfully.")
            elif choice == "5":
                member_id = _read_nonempty("Member ID to delete: ")
                print("Member deleted." if manager.delete_member(member_id) else "Member not found.")
            elif choice == "6":
                print("Goodbye.")
                break
            else:
                print("Choose an option from 1 to 6.")
        except ValueError as error:
            print(f"Could not complete the operation: {error}")


if __name__ == "__main__":
    run()
