from read import read_products_from_file
from write import add_product_to_file
from datetime import datetime


def add_new_product():
    """ Function to add a new product to the inventory. """
    print("\n == == Add New Product == ==\n")
    print("Please enter the product details:")
    print("Note: All fields are mandatory.")
    print("Type 'exit' at any time to cancel the product entry.\n")

    while True:
        product_name = input("Product Name: ")
        if not product_name:
            print("Product name cannot be empty!")
            continue
        if exit_check(product_name, "Product"):
            return
        break

    while True:
        brand_name = input("Brand Name: ")
        if not brand_name:
            print("Brand name cannot be empty!")
            continue
        if exit_check(brand_name, "Product"):
            return
        break

    while True:
        try:
            stock_input = input("Stock Quantity: ").strip()
            if not stock_input:
                print("Stock quantity cannot be empty!")
                continue
            if exit_check(stock_input, "Product"):
                return
            stock_quantity = int(stock_input)
            if stock_quantity < 0:
                print("Stock quantity cannot be negative!")
                continue
        except ValueError:
            print("Invalid input! Stock quantity should be a number.")
            continue
        break

    while True:
        cost_input = input("Cost Price (Rs): ").strip()
        if not cost_input:
            print("Cost price cannot be empty!")
            continue
        if exit_check(cost_input, "Product"):
            return
        try:
            cost_price = float(cost_input)
            if cost_price < 0:
                print("Cost price cannot be negative!")
                continue
        except ValueError:
            print("Invalid input! Cost price should be a number.")
            continue
        break

    while True:
        country_of_origin = input("Country of Origin: ").strip()
        if not country_of_origin:
            print("Country of origin cannot be empty!")
            continue
        if exit_check(country_of_origin, "Product"):
            return
        break

    new_product = {
        'product_name': product_name,
        'brand_name': brand_name,
        'stock_quantity': stock_quantity,
        'cost_price': cost_price,
        'country_of_origin': country_of_origin
    }

    add_product_to_file(new_product)


def display_product_data(product_list, add_sales=False):
    """ Function to display product data in a formatted table. """
    print("\n== Product List ==\n")

    if not product_list:
        print("No products available.\n")
        return

    # Set headers based on mode
    if add_sales:
        header_price = "Selling Price (Rs)"
    else:
        header_price = "Cost Price (Rs)"

    # Print headers
    print(f"+{'-'*25}+{'-'*15}+{'-'*8}+{'-'*20}+{'-'*15}+")
    print(f"| {'Product Name':<23} | {'Brand':<13} | {'Stock':>6} | {header_price:>18} | {'Origin':<13} |")
    print(f"+{'-'*25}+{'-'*15}+{'-'*8}+{'-'*20}+{'-'*15}+")

    # Print product rows
    for product in product_list:
        price = product['cost_price'] * 2 if add_sales else product['cost_price']
        print(f"| {product['product_name']:<23} | {product['brand_name']:<13} | "
              f"{product['stock_quantity']:>6} | {price:>18.2f} | {product['country_of_origin']:<13} |")

    print(f"+{'-'*25}+{'-'*15}+{'-'*8}+{'-'*20}+{'-'*15}+")



def update_product_in_file(products):
    """Rewrites the entire product list to the file after stock update."""
    try:
        with open("products.txt", 'w') as file:
            for product in products:
                file.write(f"{product['product_name']}, {product['brand_name']}, "
                           f"{product['stock_quantity']}, {product['cost_price']}, "
                           f"{product['country_of_origin']}\n")
        print("Product stock updated successfully in the file.")
    except Exception as e:
        print(f"[ERROR] Could not update the product file: {e}")


def sales(sales_cost=False):
    """ Function to handle sales operations. """
    print("\n == == Sales == ==\n")
    print("Please enter the sales details:")
    print("Note: All fields are mandatory.")
    print("Type 'exit' at any time to cancel the sale.\n")

    try:
        products = read_products_from_file()
        if not products:
            print("No products available for sale.")
            return

        display_product_data(products, add_sales=True)

        while True:
            customer_name = input("Enter the customer name: ").strip()
            if exit_check(customer_name, "Sales"):
                return
            if not customer_name:
                print("Customer name cannot be empty!")
                continue
            break

        items = []
        total_price = 0

        while True:
            while True:
                product_name = input("Enter the product name you want to sell: ").strip()
                if exit_check(product_name, "Sales"):
                    return
                if not product_name:
                    print("Product name cannot be empty!")
                    continue
                break

            product = next((p for p in products if p['product_name'].lower() == product_name.lower()), None)
            if not product:
                print("Product not found. Try again.")
                continue

            while True:
                quantity_input = input("Enter the quantity you want to sell: ").strip()
                if exit_check(quantity_input, "Sales"):
                    return
                try:
                    quantity = int(quantity_input)
                    if quantity <= 0:
                        print("Quantity must be a positive number.")
                        continue
                    break
                except ValueError:
                    print("Invalid input! Quantity should be a number.")
                    continue

            selling_price = product['cost_price'] * 3 if sales_cost else product['cost_price']
            free_items = quantity // 3
            total_quantity = quantity + free_items

            if product['stock_quantity'] >= total_quantity:
                product['stock_quantity'] -= total_quantity
                item_total_price = selling_price * quantity
                total_price += item_total_price

                print(f"Sold {quantity} of {product['product_name']} (including {free_items} free items).")
                print(f"Total price for {quantity} items: Rs. {item_total_price:.2f}")

                items.append({
                    'product_name': product['product_name'],
                    'brand_name': product['brand_name'],
                    'quantity': quantity,
                    'free_items': free_items,
                    'rate': selling_price,
                    'price': item_total_price
                })

                update_product_in_file(products)
            else:
                print("Not enough stock available for the offer.")

            more = input("Do you want to sell more items to this customer? (yes/no): ").strip().lower()
            if more != 'yes':
                break

        if items:
            transaction_time = datetime.now()
            generate_sales_invoice(customer_name, items, quantity, total_price, transaction_time)
            print(f"\n[INFO] Transaction completed at {transaction_time.strftime('%Y-%m-%d %H:%M:%S')}")
        else:
            print("No items were sold, so no invoice was generated.")

    except Exception as e:
        print(f"[ERROR] An error occurred while processing the sale: {e}")


def restock():
    """ Function to handle multiple restocking of products in one transaction. """
    print("\n == == Restock == ==\n")
    print("Please enter the restock details:")
    print("Note: All fields are mandatory.")
    print("Type 'exit' at any time to cancel the restock.\n")
    try:
        products = read_products_from_file()
        if not products:
            print("No products available for restocking.")
            return

        while True:
            supplier_name = input("Enter the supplier name: ")
            if not supplier_name:
                print("Supplier name cannot be empty!")
                continue
            if exit_check(supplier_name, "Restock"):
                return
            break

        items = []
        total_price = 0

        while True:
            while True:
                product_name = input("Enter the product name you want to restock: ")
                if not product_name:
                    print("Product name cannot be empty!")
                    continue
                if exit_check(product_name, "Restock"):
                    return
                break

            while True:
                brand_name = input("Enter the brand name: ")
                if not brand_name:
                    print("Brand name cannot be empty!")
                    continue
                if exit_check(brand_name, "Restock"):
                    return
                break

            while True:
                quantity_input = input("Enter the quantity you want to add: ").strip()
                if exit_check(quantity_input, "Restock"):
                    return
                if not quantity_input:
                    print("Quantity cannot be empty!")
                    continue
                try:
                    quantity = int(quantity_input)
                    if quantity <= 0:
                        print("Quantity must be a positive number.")
                        continue
                except ValueError:
                    print("Invalid input! Quantity and price must be numbers.")
                    continue
                break

            while True:
                price_input = input("Enter the cost price (Rs): ").strip()
                if exit_check(price_input, "Restock"):
                    return
                if not price_input:
                    print("Cost price cannot be empty!")
                    continue
                try:
                    price = float(price_input)
                    if price < 0:
                        print("Cost price cannot be negative!")
                        continue
                except ValueError:
                    print("Invalid input! Cost price must be a number.")
                    continue
                break

            found = False
            for product in products:
                if product['product_name'].lower() == product_name.lower():
                    found = True
                    product['stock_quantity'] += quantity
                    product['cost_price'] = price
                    if product['brand_name'].lower() != brand_name.lower():
                        product['brand_name'] = brand_name
                    print(f"Restocked {quantity} of {product['product_name']}.")
                    break

            if not found:
                print("Product not found. Adding new product to the file.")
                new_product = {
                    'product_name': product_name,
                    'brand_name': brand_name,
                    'stock_quantity': quantity,
                    'cost_price': price,
                    'country_of_origin': "Unknown"
                }
                products.append(new_product)

            item_total_price = price * quantity
            total_price += item_total_price
            items.append({
                'product_name': product_name,
                'brand_name': brand_name,
                'quantity': quantity,
                'rate': price,
                'total_price': item_total_price
            })

            more = input("Do you want to restock another item? (yes/no): ").strip().lower()
            if more != 'yes':
                break

        update_product_in_file(products)
        transaction_time = datetime.now()

        if items:
            generate_restock_invoice(supplier_name, items, total_price, transaction_time)
            print(f"Transaction completed at {transaction_time.strftime('%Y-%m-%d %H:%M:%S')}")
        else:
            print("No items were restocked, no invoice generated.")

    except Exception as e:
        print(f"[ERROR] An error occurred while processing the restock: {e}")





def generate_sales_invoice(customer_name, items, quantity, total_price, transaction_time):
    show_time = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"sales_invoice_{customer_name.replace(' ', '_')}__{show_time}.txt"
    try:
        with open(filename, 'w') as file:
            file.write("=== Sales Invoice ===\n")
            file.write(f"Customer Name: {customer_name}\n")
            file.write(f"Transaction Time: {transaction_time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            file.write(f"{'Product':20}{'Brand':15}{'Quantity':15}{'Free Items':18}{'Rate':18}{'Price':20}\n")
            file.write("=" * 95 + "\n")
            for item in items:
                file.write(f"{item['product_name']:20}{item['brand_name']:15}{quantity:5}{item['free_items']:15}{item['rate']:18}{item['price']:20}\n")
            file.write("-" * 95 + "\n")
            file.write(f"{'Total Price:':>85}{total_price:>5.2f}\n")
            file.write("=" * 95 + "\n")
            file.write("Thank you for your purchase!\n")
        print("Sales invoice generated successfully.")
    except Exception as e:
        print(f"[ERROR] Could not generate the sales invoice: {e}")


def generate_restock_invoice(supplier_name, items, total_price, transaction_time):
    show_time = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"restock_invoice_{supplier_name.replace(' ', '_')}__{show_time}.txt"
    try:
        with open(filename, 'w') as file:
            file.write("=== Restock Invoice ===\n")
            file.write(f"Supplier Name: {supplier_name}\n")
            file.write(f"Transaction Time: {transaction_time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            file.write(f"{'Product':20}{'Brand':20}{'Quantity':15}{'Rate':15}{'Price':20}\n")
            file.write("=" * 85 + "\n")
            for item in items:
                file.write(f"{item['product_name']:20}{item['brand_name']:20}{item['quantity']:5}{item['rate']:10}{item['total_price']:20.2f}\n")
            file.write("-" * 85 + "\n")
            file.write(f"{'Total Price:':>65}{total_price:>5.2f}\n")
            file.write("=" * 85 + "\n")
            file.write("Thank you for your business!\n")
        print("Restock invoice generated successfully.")
    except Exception as e:
        print(f"[ERROR] Could not generate the restock invoice: {e}")


def exit_check(input_value, work):
    if input_value.lower() == "exit":
        print(f"[INFO] {work} entry cancelled.")
        return True
    return False
