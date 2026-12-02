PRODUCTS = [
    {"title": "Notebook (200 pages)", "price": 80, "in_stock": True},
    {"title": "Ball Pen (blue)", "price": 25, "in_stock": True},
    {"title": "Sketch Pen Set", "price": 199, "in_stock": False},
    {"title": "Geometry Box", "price": 250, "in_stock": True},
    {"title": "Headphones", "price": 450, "in_stock": True}

]


def add_to_cart(cart, product):
    if not product["in_stock"]:
        return False
    cart.append(product)
    return True


def cart_total(cart):
    return sum(product["price"] for product in cart)


def apply_discount(total, code):
    if code == "SALE10":
        return round(total * 0.9, 2)
    return total


if __name__ == "__main__":
    cart = []
    for product in PRODUCTS:
        added = add_to_cart(cart, product)
        print(f"{product['title']}: {'added' if added else 'sold out, skipped'}")

    total = cart_total(cart)
    print(f"Cart total: Rs {total}")
    print(f"With SALE10: Rs {apply_discount(total, 'SALE10')}")
