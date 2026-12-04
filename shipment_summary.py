import csv
from decimal import Decimal


# Step 1: Define the input file and warehouse names.
INPUT_FILE = "orders.csv"
WAREHOUSES = ["Chennai", "Madurai", "Pune"]


# Step 2: Read the CSV file and calculate order details.
def analyze_orders(filename):

    # Create dictionaries to store revenue and pending orders.
    revenue = {warehouse: Decimal("0.00") for warehouse in WAREHOUSES}
    pending = {warehouse: 0 for warehouse in WAREHOUSES}

    # Initialize the cancelled order count.
    cancelled = 0

    # Open the CSV file and read its contents using DictReader.
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        # Process each order one by one.
        for order in reader:
            warehouse = order["warehouse"].strip()
            status = order["status"].strip()

            # Calculate revenue only for shipped orders.
            if status == "Shipped":
                if warehouse in revenue:
                    quantity = int(order["quantity"])
                    price = Decimal(order["unit_price"])
                    revenue[warehouse] += quantity * price

            # Count pending orders for each warehouse.
            elif status == "Pending":
                if warehouse in pending:
                    pending[warehouse] += 1

            # Count cancelled orders without adding revenue.
            elif status == "Cancelled":
                cancelled += 1

    return revenue, pending, cancelled


# Step 3: Find the warehouse with the most pending orders.
def find_most_pending(pending):

    # Sort warehouses alphabetically and find the highest count.
    warehouse = max(sorted(pending), key=lambda w: pending[w])

    return warehouse, pending[warehouse]


# Step 4: Calculate the total shipped revenue.
def calculate_total(revenue):

    # Add the revenue of all warehouses.
    return sum(revenue.values(), Decimal("0.00"))


# Step 5: Prepare the summary report.
def generate_summary(revenue, pending, cancelled):

    # Create an empty list to store the output lines.
    lines = []

    # Add the shipped revenue heading.
    lines.append("Shipped revenue by warehouse:")

    # Add revenue details in alphabetical order.
    for warehouse in sorted(revenue):
        lines.append(f"{warehouse}: Rs {revenue[warehouse]:.2f}")

    # Add the total number of cancelled orders.
    lines.append(f"Orders cancelled: {cancelled}")

    # Add the warehouse with the most pending orders.
    warehouse, count = find_most_pending(pending)
    lines.append(
        f"Warehouse with most pending orders: {warehouse} ({count})"
    )

    # Add the total shipped revenue.
    total = calculate_total(revenue)
    lines.append(f"Total shipped revenue: Rs {total:.2f}")

    return lines


# Step 6: Save the summary report to summary.txt.
def save_summary(lines):

    # Write each summary line into the output file.
    with open("summary.txt", "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")


# Step 7: Execute the main program.
def main():

    # Analyze the orders from the CSV file.
    revenue, pending, cancelled = analyze_orders(INPUT_FILE)

    # Generate the summary report.
    summary = generate_summary(revenue, pending, cancelled)

    # Display the summary on the screen.
    for line in summary:
        print(line)

    # Save the same summary into summary.txt.
    save_summary(summary)


# Step 8: Start the program.
if __name__ == "__main__":
    main()
