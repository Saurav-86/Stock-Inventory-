
def add_product_to_file(product):
    try:
        with open("products.txt", 'a') as file:
            file.write(f"{product['product_name']}, {product['brand_name']}, "
                       f"{product['stock_quantity']}, {product['cost_price']}, "
                       f"{product['country_of_origin']}\n")
        print("Product added successfully.")
    except Exception as e:
        print(f"[ERROR] Could not write to file: {e}")