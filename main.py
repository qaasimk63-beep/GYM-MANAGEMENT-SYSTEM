class PaymentManager:
    def __init__(self):
        self.payments = []
        self.next_id = 1

    def record_payment(self, member_id, amount, payment_date):
        if amount <= 0:
            raise ValueError("Payment amount must be greater than zero")
        if payment_date == "":
            raise ValueError("Payment date is required")

        payment = {
            "id": self.next_id,
            "member_id": member_id,
            "amount": amount,
            "payment_date": payment_date,
        }
        self.payments.append(payment)
        self.next_id = self.next_id + 1
        return payment["id"]

    def display_payments(self):
        if len(self.payments) == 0:
            print("No payment records.")
            return

        print("\nPAYMENT LIST")
        for payment in self.payments:
            print(
                str(payment["id"]) + ". " +
                "Member ID: " + str(payment["member_id"]) + " | Rs. " +
                format(payment["amount"], ".2f") + " | " +
                payment["payment_date"]
            )

    def calculate_revenue(self):
        total = 0
        for payment in self.payments:
            total = total + payment["amount"]
        return total


class GymReport:
    def __init__(self, payment_manager):
        self.payment_manager = payment_manager

    def display_report(self):
        print("\nGYM REPORT")
        print("Total payment records: " +
              str(len(self.payment_manager.payments)))
        print("Total revenue: Rs. " +
              format(self.payment_manager.calculate_revenue(), ".2f"))


class GymManagementSystem:
    def __init__(self):
        self.payments = PaymentManager()
        self.report = GymReport(self.payments)

    def read_number(self, prompt):
        try:
            return int(input(prompt).strip())
        except ValueError as error:
            raise ValueError("Please enter a whole number") from error

    def read_amount(self, prompt):
        try:
            return float(input(prompt).strip())
        except ValueError as error:
            raise ValueError("Please enter a valid payment amount") from error

    def display_menu(self):
        print("\nGYM MANAGEMENT SYSTEM")
        print("1. Record payment")
        print("2. Display payment records")
        print("3. Calculate total revenue")
        print("4. Display gym report")
        print("5. Exit")

    def run(self):
        while True:
            self.display_menu()

            try:
                choice = input("Choose an option: ").strip()

                if choice == "1":
                    member_id = self.read_number("Member ID: ")
                    amount = self.read_amount("Payment amount: ")
                    payment_date = input(
                        "Payment date (YYYY-MM-DD): "
                    ).strip()
                    payment_id = self.payments.record_payment(
                        member_id, amount, payment_date
                    )
                    print("Payment recorded with ID " + str(payment_id))

                elif choice == "2":
                    self.payments.display_payments()

                elif choice == "3":
                    total = self.payments.calculate_revenue()
                    print("Total revenue: Rs. " + format(total, ".2f"))

                elif choice == "4":
                    self.report.display_report()

                elif choice == "5":
                    print("Thank you. Goodbye.")
                    break

                else:
                    print("Invalid option. Please choose from 1 to 5.")

            except ValueError as error:
                print("Error: " + str(error))


if __name__ == "__main__":
    gym_system = GymManagementSystem()
    gym_system.run()
