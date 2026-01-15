
from read import read_products_from_file
from operation import sales, restock, display_product_data, add_new_product


def main():
    while True:
        print("\n=== WeCare Product Inventory ===")
        print("1. Display Product List")
        print("2. Add New Product")
        print("3. Sell Product")
        print("4. Restock Product")
        print("5. Exit")
        print("=================================")
        while True:
            try:
                choice = int(input("Enter your choice: "))
                if choice == 1:
                    products = read_products_from_file()
                    if products:
                        display_product_data(products,add_sales=False)
                    else:
                        print("No product data available.")
                        break
                elif choice == 2:
                    add_new_product()
                    break
        
                elif choice == 3:
                    sales(sales_cost=True)
                    break
        
                elif choice == 4:
                    restock()
                    break

                elif choice == 5:
                    print("=================================")
                    print("WeCare Product Inventory")
                
                    print("Thank you for using our inventory system.")
                    print("=================================")

                    exit()
                
                else:
                    print("Invalid choice. Please select 1, 2, 3, 4, or 5.")
                    continue
            except FileNotFoundError:
                print("[ERROR] File 'products.txt' not found.")
                continue
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue
        

        

if __name__ == "__main__":
    main()