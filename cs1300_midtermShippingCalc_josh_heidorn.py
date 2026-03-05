# Shipping Cost Calculator

weight = float(input("Enter package weight (lbs): "))
destination = input("Enter destination (domestic/international): ").lower()
premium = input("Premium member? (yes/no): ").lower()

cost = 0

if destination == "domestic":

    if weight <= 5:
        cost = 5.00
    elif weight <= 20:
        cost = 5.00 + (weight - 5) * 0.75
    else:
        cost = 16.25 + (weight - 20) * 0.50

elif destination == "international":

    if weight <= 5:
        cost = 15.00
    elif weight <= 20:
        cost = 15.00 + (weight - 5) * 2.00
    else:
        cost = 45.00 + (weight - 20) * 1.50

else:
    print("Invalid destination.")
    exit()

# Premium discount
if premium == "yes":
    cost = cost * 0.5

print("--- Shipping Label ---")
print(f"Weight: {weight:.2f} lbs")
print(f"Destination: {destination.capitalize()}")
print(f"Premium member: {premium.capitalize()}")
print(f"Shipping cost: ${cost:.2f}")
print("----------------------")