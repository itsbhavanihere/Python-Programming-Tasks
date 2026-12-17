def calculate_gst(price, rate):
    return price * rate / 100

def make_bill(products):
    subtotal = 0
    total_gst = 0
    print("Number of products:", len(products))
    print(f"{'Product':15} {'Price':>8} {'Rate':>6} {'GST':>8}")

    for name, price, rate in sorted(products, key=lambda p: p[2]):
        gst = calculate_gst(price, rate)
        subtotal += price
        total_gst += gst
        print(f"{name:15} {price:8.2f} {rate:5}% {gst:8.2f}")

    print(f"Subtotal: Rs. {subtotal:.2f}")
    print(f"Total GST: Rs. {total_gst:.2f}")
    print(f"Total bill: Rs. {subtotal + total_gst:.2f}")

products = [
    ("Headphones", 1500, 18),
    ("Notebook", 120, 5),
    ("Backpack", 900, 12)
]
make_bill(products)
