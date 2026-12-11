"""
Restaurant Ordering System - Python OOP implementation
Based on the supplied UML class diagram.

Run:
    python restaurant_ordering_system.py

This is a class-based starter implementation. It models the UML attributes,
operations, inheritance, and main object relationships. Data is kept in memory.
"""

from abc import ABC, abstractmethod
from datetime import date


class CustomerInfo:
    def __init__(self, customer_id: int, customer_name: str,
                 phone_number: str, email: str):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.phone_number = phone_number
        self.email = email

    def register_customer(self):
        print(f"Customer {self.customer_name} registered.")

    def update_customer_info(self, customer_name=None,
                             phone_number=None, email=None):
        if customer_name is not None:
            self.customer_name = customer_name
        if phone_number is not None:
            self.phone_number = phone_number
        if email is not None:
            self.email = email
        print("Customer information updated.")

    def display_customer_info(self):
        print(f"Customer ID: {self.customer_id}")
        print(f"Name: {self.customer_name}")
        print(f"Phone: {self.phone_number}")
        print(f"Email: {self.email}")


class Student:
    def __init__(self, student_id: str, student_status: str):
        self.student_id = student_id
        self.student_status = student_status

    def save_student(self):
        print(f"Student {self.student_id} saved.")

    def claim_student_voucher(self):
        eligible = self.student_status.lower() == "active"
        print("Student voucher claimed." if eligible
              else "Student is not eligible for a voucher.")
        return eligible


class Discount:
    def __init__(self, discount_id: int, discount_name: str,
                 discount_percentage: float, discount_amount: float):
        self.discount_id = discount_id
        self.discount_name = discount_name
        self.discount_percentage = discount_percentage
        self.discount_amount = discount_amount

    def calculate_discount(self, original_total: float) -> float:
        if self.discount_percentage > 0:
            return original_total * self.discount_percentage / 100
        return self.discount_amount

    def validate_discount(self) -> bool:
        return (self.discount_percentage >= 0
                and self.discount_amount >= 0)


class StudentDiscount(Discount):
    def __init__(self, discount_id: int, discount_name: str,
                 discount_percentage: float, discount_amount: float,
                 verification_status: str):
        super().__init__(discount_id, discount_name,
                         discount_percentage, discount_amount)
        self.verification_status = verification_status

    def verify_student_eligibility(self) -> bool:
        return self.verification_status.lower() == "verified"

    def apply_discount(self, original_total: float) -> float:
        if not self.verify_student_eligibility() or not self.validate_discount():
            return 0.0
        return self.calculate_discount(original_total)


class Stall:
    def __init__(self, stall_id: int, stall_name: str,
                 stall_location: str, operating_hours: str):
        self.stall_id = stall_id
        self.stall_name = stall_name
        self.stall_location = stall_location
        self.operating_hours = operating_hours
        self.menu_items = []
        self.staff_members = []

    def display_stall_info(self):
        print(f"{self.stall_name} (Stall {self.stall_id})")
        print(f"Location: {self.stall_location}")
        print(f"Operating hours: {self.operating_hours}")

    def update_stall_info(self, stall_name=None,
                          stall_location=None, operating_hours=None):
        if stall_name is not None:
            self.stall_name = stall_name
        if stall_location is not None:
            self.stall_location = stall_location
        if operating_hours is not None:
            self.operating_hours = operating_hours

    def add_menu_item(self, item):
        self.menu_items.append(item)

    def display_stall_menu(self):
        print(f"\nMenu for {self.stall_name}")
        for item in self.menu_items:
            item.display_menu_item()

    def add_staff(self, staff):
        self.staff_members.append(staff)


class CustomerOrder:
    def __init__(self, order_id: int, order_date,
                 order_status: str, total_amount: float,
                 voucher_code: str = "", discount_amount: float = 0):
        self.order_id = order_id
        self.order_date = order_date
        self.order_status = order_status
        self.total_amount = total_amount
        self.voucher_code = voucher_code
        self.discount_amount = discount_amount
        self.order_items = []
        self.payment = None
        self.receipt = None

    def create_order(self):
        self.order_status = "Pending"
        print(f"Order {self.order_id} created.")

    def add_menu_item(self, order_item):
        self.order_items.append(order_item)

    def calculate_total(self) -> float:
        self.total_amount = sum(item.calculate_subtotal()
                                for item in self.order_items)
        return self.total_amount

    def apply_discount(self, discount):
        amount = discount.apply_discount(self.calculate_total()) \
            if isinstance(discount, StudentDiscount) \
            else discount.calculate_discount(self.calculate_total())
        self.discount_amount = min(amount, self.total_amount)
        self.total_amount -= self.discount_amount
        return self.total_amount

    def update_order_status(self, status: str):
        self.order_status = status

    def cancel_order(self):
        self.order_status = "Cancelled"

    def apply_voucher(self, code: str, student_id: str,
                      discount: Discount):
        self.voucher_code = code
        if isinstance(discount, StudentDiscount):
            if not discount.verify_student_eligibility():
                return False
        self.apply_discount(discount)
        return True


class Receipt:
    def __init__(self, receipt_id: int, receipt_date,
                 total_paid: float):
        self.receipt_id = receipt_id
        self.receipt_date = receipt_date
        self.total_paid = total_paid

    def generate_receipt(self, order):
        self.total_paid = order.total_amount
        self.receipt_date = date.today()
        print("Receipt generated.")

    def display_receipt(self):
        print(f"\nReceipt ID: {self.receipt_id}")
        print(f"Date: {self.receipt_date}")
        print(f"Total paid: RM{self.total_paid:.2f}")

    def save_receipt(self):
        print("Receipt saved (in this program's memory).")


class OrderItem:
    def __init__(self, quantity: int, subtotal: float = 0):
        self.quantity = quantity
        self.subtotal = subtotal
        self.menu_item = None

    def calculate_subtotal(self, menu_item=None) -> float:
        if menu_item is not None:
            self.menu_item = menu_item
        if self.menu_item is None:
            return self.subtotal
        self.subtotal = self.quantity * self.menu_item.price
        return self.subtotal

    def update_quantity(self, quantity: int):
        if quantity < 1:
            raise ValueError("Quantity must be at least 1.")
        self.quantity = quantity
        self.calculate_subtotal()


class Payment(ABC):
    def __init__(self, payment_id: int, payment_date,
                 payment_amount: float, payment_status: str):
        self.payment_id = payment_id
        self.payment_date = payment_date
        self.payment_amount = payment_amount
        self.payment_status = payment_status

    @abstractmethod
    def process_payment(self) -> bool:
        pass

    def verify_payment(self) -> bool:
        return self.payment_status.lower() == "paid"


class CashPayment(Payment):
    def __init__(self, payment_id: int, payment_date,
                 payment_amount: float, payment_status: str,
                 cash_received: float, change_amount: float = 0):
        super().__init__(payment_id, payment_date,
                         payment_amount, payment_status)
        self.cash_received = cash_received
        self.change_amount = change_amount

    def calculate_change(self) -> float:
        self.change_amount = self.cash_received - self.payment_amount
        return self.change_amount

    def confirm_cash_payment(self) -> bool:
        return self.cash_received >= self.payment_amount

    def process_payment(self) -> bool:
        if not self.confirm_cash_payment():
            self.payment_status = "Failed"
            print("Insufficient cash received.")
            return False
        self.calculate_change()
        self.payment_status = "Paid"
        print(f"Cash payment successful. Change: RM{self.change_amount:.2f}")
        return True


class QRPayment(Payment):
    def __init__(self, payment_id: int, payment_date,
                 payment_amount: float, payment_status: str,
                 qr_reference: str):
        super().__init__(payment_id, payment_date,
                         payment_amount, payment_status)
        self.qr_reference = qr_reference

    def generate_qr_code(self):
        print(f"Use your banking app to scan the QR code. "
              f"Reference: {self.qr_reference}")

    def verify_qr_payment(self) -> bool:
        # A real application would verify this with a payment provider.
        return bool(self.qr_reference.strip())

    def process_payment(self) -> bool:
        if not self.verify_qr_payment():
            self.payment_status = "Failed"
            print("QR payment could not be verified.")
            return False
        self.payment_status = "Paid"
        print("QR payment marked as paid (demo only).")
        return True


class Staff:
    def __init__(self, staff_id: int, staff_name: str, password: str):
        self.staff_id = staff_id
        self.staff_name = staff_name
        self.password = password

    def login(self, entered_password: str) -> bool:
        success = entered_password == self.password
        print("Login successful." if success else "Incorrect password.")
        return success

    def logout(self):
        print(f"{self.staff_name} logged out.")

    def view_stall_orders(self, orders):
        for order in orders:
            print(f"Order {order.order_id}: {order.order_status}")


class StallAdmin(Staff):
    def __init__(self, staff_id: int, staff_name: str,
                 password: str, admin_level: str):
        super().__init__(staff_id, staff_name, password)
        self.admin_level = admin_level

    def add_menu_item(self, stall, item):
        stall.add_menu_item(item)

    def edit_menu_item(self, item, item_name=None,
                       price=None, description=None):
        item.update_menu_item(item_name, price, description)

    def delete_menu_item(self, stall, menu_item_id: int):
        stall.menu_items = [
            item for item in stall.menu_items
            if item.menu_item_id != menu_item_id
        ]

    def update_menu_item(self, item, item_name=None,
                         price=None, description=None):
        item.update_menu_item(item_name, price, description)

    def update_menu_item_image(self, item, image_path: str):
        # The UML includes this operation; the image path is stored as metadata.
        item.image_path = image_path

    def view_sales_report(self, report):
        report.display_report()


class KitchenStaff(Staff):
    def __init__(self, staff_id: int, staff_name: str,
                 password: str, station_name: str):
        super().__init__(staff_id, staff_name, password)
        self.station_name = station_name

    def view_order_queue(self, orders):
        for order in orders:
            if order.order_status in ("Pending", "Preparing"):
                print(f"Order {order.order_id}: {order.order_status}")

    def mark_order_preparing(self, order):
        order.update_order_status("Preparing")

    def mark_order_ready(self, order):
        order.update_order_status("Ready")


class Cashier(Staff):
    def __init__(self, staff_id: int, staff_name: str,
                 password: str, counter_no: int):
        super().__init__(staff_id, staff_name, password)
        self.counter_no = counter_no

    def confirm_payment(self, payment: Payment) -> bool:
        return payment.verify_payment()

    def update_payment(self, payment: Payment):
        payment.payment_status = "Paid"

    def mark_order_completed(self, order):
        order.update_order_status("Completed")


class MenuItem:
    def __init__(self, menu_item_id: int, item_name: str,
                 price: float, description: str):
        self.menu_item_id = menu_item_id
        self.item_name = item_name
        self.price = price
        self.description = description
        self.image_path = ""

    def display_menu_item(self):
        print(f"{self.menu_item_id}. {self.item_name} "
              f"- RM{self.price:.2f} ({self.description})")

    def update_menu_item(self, item_name=None,
                         price=None, description=None):
        if item_name is not None:
            self.item_name = item_name
        if price is not None:
            if price < 0:
                raise ValueError("Price cannot be negative.")
            self.price = price
        if description is not None:
            self.description = description

    def update_price(self, price: float):
        if price < 0:
            raise ValueError("Price cannot be negative.")
        self.price = price

    def check_availability(self) -> bool:
        return True


class Drink(MenuItem):
    def __init__(self, menu_item_id: int, item_name: str,
                 price: float, description: str, size: str,
                 temperature: str, ice_level: str, sugar_level: str):
        super().__init__(menu_item_id, item_name, price, description)
        self.size = size
        self.temperature = temperature
        self.ice_level = ice_level
        self.sugar_level = sugar_level

    def select_size(self, size: str):
        self.size = size

    def set_temperature(self, temperature: str):
        self.temperature = temperature

    def customise_drink(self, ice_level=None, sugar_level=None):
        if ice_level is not None:
            self.ice_level = ice_level
        if sugar_level is not None:
            self.sugar_level = sugar_level

    def calculate_size_price(self) -> float:
        # The UML does not specify size-based price rules, so base price is used.
        return self.price

    def display_menu_item(self):
        super().display_menu_item()
        print(f"   Size: {self.size}, Temperature: {self.temperature}, "
              f"Ice: {self.ice_level}, Sugar: {self.sugar_level}")


class SalesReport:
    def __init__(self, report_id: int, report_date,
                 total_sales: float, total_orders: int):
        self.report_id = report_id
        self.report_date = report_date
        self.total_sales = total_sales
        self.total_orders = total_orders

    def record_sales(self, order):
        if order.order_status == "Completed":
            self.total_sales += order.total_amount
            self.total_orders += 1

    def generate_report(self, start_date=None, end_date=None):
        print(f"Sales report {self.report_id}")
        print(f"Period: {start_date} to {end_date}")
        print(f"Total sales: RM{self.total_sales:.2f}")
        print(f"Total orders: {self.total_orders}")

    def display_report(self):
        self.generate_report(self.report_date, self.report_date)

    def export_report(self):
        # Simple text export; no external packages are needed.
        filename = f"sales_report_{self.report_id}.txt"
        with open(filename, "w", encoding="utf-8") as file:
            file.write(f"Sales Report {self.report_id}\\n")
            file.write(f"Date: {self.report_date}\\n")
            file.write(f"Total sales: RM{self.total_sales:.2f}\\n")
            file.write(f"Total orders: {self.total_orders}\\n")
        print(f"Report exported to {filename}.")


def demo():
    """Small demonstration showing how the UML classes work together."""
    print("=== RESTAURANT ORDERING SYSTEM DEMO ===")

    customer = CustomerInfo(
        1, "Nabila", "0123456789", "nabila@example.com"
    )
    customer.register_customer()

    student = Student("STU001", "Active")
    student.save_student()
    student.claim_student_voucher()

    stall = Stall(1, "Sarawak Bites", "Campus", "9:00 AM - 5:00 PM")
    food = MenuItem(101, "Chicken Rice", 6.00, "Chicken with rice")
    drink = Drink(
        102, "Iced Matcha", 8.00, "Matcha with milk",
        "Large", "Cold", "Less ice", "Less sugar"
    )
    stall.add_menu_item(food)
    stall.add_menu_item(drink)
    stall.display_stall_info()
    stall.display_stall_menu()

    order = CustomerOrder(1001, date.today(), "Pending", 0)
    order.add_menu_item(OrderItem(2))
    order.order_items[-1].calculate_subtotal(food)
    order.add_menu_item(OrderItem(1))
    order.order_items[-1].calculate_subtotal(drink)

    print(f"Order subtotal: RM{order.calculate_total():.2f}")

    student_discount = StudentDiscount(
        1, "Student Discount", 10, 0, "Verified"
    )
    order.apply_discount(student_discount)
    print(f"Total after discount: RM{order.total_amount:.2f}")

    payment = CashPayment(
        5001, date.today(), order.total_amount, "Pending",
        cash_received=20.00
    )
    if payment.process_payment():
        order.payment = payment
        order.update_order_status("Paid")

        receipt = Receipt(9001, date.today(), order.total_amount)
        receipt.generate_receipt(order)
        receipt.display_receipt()

        cashier = Cashier(20, "Aiman", "1234", 1)
        cashier.mark_order_completed(order)

        report = SalesReport(1, date.today(), 0, 0)
        report.record_sales(order)
        report.display_report()


if __name__ == "__main__":
    demo()
