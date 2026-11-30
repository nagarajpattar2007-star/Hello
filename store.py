products = ["Shoes", "Clothes", "Smartphone", "Smart Watch"]
total = 0.0

for item in products:
    price = float(input(f"Enter price for {item} (Rs.): "))
    total += price

print(f"\nPurchased Items: {', '.join(products)}")
print(f"Total Purchase Amount: Rs. {total:.2f}")