def km_to_miles(km): return km * 0.621371
def miles_to_km(miles): return miles * 1.60934
def celsius_to_fahrenheit(c): return (c * 9/5) + 32
def fahrenheit_to_celsius(f): return (f - 32) * 5/9
def kg_to_lbs(kg): return kg * 2.20462
def lbs_to_kg(lbs): return lbs / 2.20462

if __name__ == "__main__":
    print(f"10 km = {km_to_miles(10):.2f} miles")
    print(f"100°F = {fahrenheit_to_celsius(100):.2f}°C")
    print(f"70 kg = {kg_to_lbs(70):.2f} lbs")
