"""
Smart Pharmacy Inventory and Sales System
Processes medicine sales, updates stock, and calculates daily revenue.
"""


def get_positive_integer(prompt):
    """Read an integer greater than zero."""
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter an integer greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_non_negative_integer(prompt):
    """Read an integer that is zero or greater."""
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
            print("Value cannot be negative. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_positive_price(prompt):
    """Read a price greater than zero."""
    while True:
        try:
            price = float(input(prompt))
            if price > 0:
                return price
            print("Price must be greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a numeric price.")


def get_medicine_name(prompt):
    """Read a medicine name that is not empty."""
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Medicine name cannot be empty.")


def main():
    """Process each medicine and print the daily sales summary."""
    print("=" * 55)
    print("          SMART PHARMACY INVENTORY AND SALES")
    print("=" * 55)

    medicine_count = get_positive_integer("How many medicines will you process? ")

    total_revenue = 0.0
    restock_count = 0

    for medicine_number in range(1, medicine_count + 1):
        print(f"\n--- Medicine {medicine_number} of {medicine_count} ---")

        medicine_name = get_medicine_name("Medicine name: ")
        stock = get_non_negative_integer("Available stock: ")
        price = get_positive_price("Price per unit (PKR): ")

        # Do not accept a sale quantity greater than the available stock.
        while True:
            quantity_sold = get_non_negative_integer("Quantity sold: ")
            if quantity_sold <= stock:
                break
            print(
                f"Cannot sell {quantity_sold} units. "
                f"Only {stock} units are available."
            )

        sale_amount = price * quantity_sold
        remaining_stock = stock - quantity_sold

        # Accumulate revenue from every medicine.
        total_revenue += sale_amount

        print("\nMedicine Sale Details")
        print(f"Medicine              : {medicine_name}")
        print(f"Quantity sold         : {quantity_sold}")
        print(f"Price per unit        : Rs. {price:,.2f}")
        print(f"Sale amount           : Rs. {sale_amount:,.2f}")
        print(f"Remaining stock       : {remaining_stock}")

        # A stock level below 10 requires restocking.
        if remaining_stock < 10:
            print("WARNING: Low stock. This medicine needs restocking.")
            restock_count += 1
        else:
            print("Stock status          : Sufficient")

    print("\n" + "=" * 55)
    print("                  DAILY PHARMACY REPORT")
    print("=" * 55)
    print(f"Medicines processed   : {medicine_count}")
    print(f"Total daily revenue   : Rs. {total_revenue:,.2f}")
    print(f"Medicines to restock  : {restock_count}")
    print("=" * 55)


if __name__ == "__main__":
    main()
