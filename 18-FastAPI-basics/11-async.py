import time

def get_user():
    time.sleep(2)
    return "User"

def get_orders():
    time.sleep(2)
    return "Orders"

def get_products():
    time.sleep(2)
    return "Products"


def main():
    user = get_user()
    orders = get_orders()
    products = get_products()

    print(user)
    print(orders)
    print(products)

if __name__ == "__main__":
    main()