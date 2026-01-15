
def read_products_from_file():
    products = []
    try:
        with open("products.txt", 'r') as file:
            for line in file:
                parts = line.strip().split(', ')
                if len(parts) == 5:
                    product = {
                        'product_name': parts[0],
                        'brand_name': parts[1],
                        'stock_quantity': int(parts[2]),
                        'cost_price': float(parts[3]),
                        'country_of_origin': parts[4]
                    }
                    products.append(product)
    except FileNotFoundError:
        print("[ERROR] File 'products.txt' not found.")
    except Exception as e:
        print(f"[ERROR] An error occurred while reading the file: {e}")
    return products

