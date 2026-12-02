import sys

import store

failures = []


def check(name, condition):
    if condition:
        print(f"PASS {name}")
    else:
        print(f"FAIL {name}")
        failures.append(name)


check(
    "five products, each with title, price and in_stock",
    len(store.PRODUCTS) == 5
    and all(
        "title" in product and "price" in product and "in_stock" in product
        for product in store.PRODUCTS
    ),
)

cart = []
added = store.add_to_cart(cart, store.PRODUCTS[0])
check("in-stock product is added to the cart", added and len(cart) == 1)

cart = []
added = store.add_to_cart(cart, store.PRODUCTS[2])
check("sold-out product is refused and cart stays empty", not added and cart == [])

cart = []
store.add_to_cart(cart, store.PRODUCTS[0])
store.add_to_cart(cart, store.PRODUCTS[1])
check(
    "cart_total adds prices (0 when empty, 105 for two items)",
    store.cart_total([]) == 0 and store.cart_total(cart) == 105,
)

check(
    "SALE10 takes 10 percent off",
    round(store.apply_discount(105, "SALE10"), 2) == 94.5,
)

check(
    "unknown discount code leaves total unchanged",
    store.apply_discount(105, "FREESHIP") == 105,
)

print("All checks passed" if not failures else f"{len(failures)} check(s) failed")
sys.exit(1 if failures else 0)
