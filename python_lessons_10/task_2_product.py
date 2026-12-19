class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

if __name__ == "__main__":
    product = Product("Laptop Lenovo LOQ", 4599.99, "Electronics")

    print(product.name)
    print(product.price)
    print(product.category)