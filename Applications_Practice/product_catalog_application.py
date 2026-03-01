class Product:
    def __init__(self):
        self.price = 0

    def capture_product_info(self):
        self.name = input("Enter product name: ")
        self.code = input("Enter product code: ")
        self.description = input("Enter product description: ")

class ProductType(Product):
    def __init__(self):
        super().__init__()
    
    def capture_more_info(self):
        self. price = float(input("Enter price: "))
        self.category = input("Enter product category: ")
        
    def search_product(self):
        self.min_price = float(input("Enter Minumum price: "))
        self.max_price = float(input("Enter Maximum price: "))
        self.search_category = input("Enter product category: ")

        if self.price == self.min_price or self.price == self.max_price and self.category == self.search_category:
            print(f"Product found: {self.name} - {self.description}. It goes for {self.price}")
        else:
            print("No product found within your price range in the category you need.")

newProduct = ProductType()
while True:
    print("**********************************")
    print("Product Catalogue")
    print("1. Add New Product")
    print("2. Search Product")
    print("3. Exit")
    
    try:
        choice = int(input("Select your option (1-3): "))
    except ValueError:
        print ("Kindly enter an integer between 1 - 3")
    else:
        match choice:
            case 1:
                newProduct.capture_product_info()
                newProduct.capture_more_info()
            case 2:
                newProduct.search_product()
            case 3:
                print("Bye shopper!")
                break
            case _:
                print("Kindly choose between 1, 2 & 3")
    