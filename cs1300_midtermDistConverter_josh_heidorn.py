# Distance Converter

distance = float(input("Enter distance: "))
unit = input("Enter unit (km/mi): ").lower()

if unit == "km":
    miles = distance * 0.621371
    print(f"{distance:.2f} km = {miles:.2f} mi")

elif unit == "mi":                          #conversions to swap units
    km = distance * 1.60934
    print(f"{distance:.2f} mi = {km:.2f} km")

else:
    print("Invalid unit.")