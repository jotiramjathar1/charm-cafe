print("This is a sample Python script.")
print("Python is a great.")
# Charm Cafe Smart Assistant Bot

menu = {
    "coffee": 80,
    "tea": 40,
    "sandwich": 120,
    "burger": 150,
    "cake": 100
}

print("=========================================")
print("☕ Charm Cafe madhe tumche swagat aahe! ☕")
print("=========================================")
print("Aajcha Menu:")
for item, price in menu.items():
    print(f"- {item.capitalize()}: Rs. {price}")
print("-----------------------------------------")

total_bill = 0

while True:
    order = input("\nTumhala kay order karayche aahe? (Bill sathi 'done' type kara): ").lower().strip()
    
    if order == "done":
        break
    elif order in menu:
        total_bill += menu[order]
        print(f"✅ {order.capitalize()} tumchya order madhe add kele aahe! (Current Bill: Rs. {total_bill})")
    else:
        print("❌ Maaf kara, ha padarth sadhya menu madhe nahi. Krupaya menu madhun nivada.")

print("\n=========================================")
print(f"🧾 Tumche ekun bill zale aahe: Rs. {total_bill}")
print("Dhanyavad! Punha bhetu!")
print("=========================================")
