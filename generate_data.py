import pandas as pd
import numpy as np
import random

# Coimbatore locations from app.py
coimbatore_locations = [
    "Gandhipuram", "RS Puram", "Saibaba Colony", "Peelamedu", "Singanallur",
    "Ganapathy", "Ramanathapuram", "Town Hall", "Ukkadam", "Podanur",
    "Kuniyamuthur", "Sundarapuram", "Madukkarai", "Sulur", "Annur",
    "Pollachi", "Valparai", "Mettupalayam", "Karamadai", "Periyanaickenpalayam"
]

property_types = ["Flat", "Apartment", "House", "Villa"]

# Base price per square foot for different locations (similar to app.py logic)
location_base_prices = {
    "Gandhipuram": 4500, "RS Puram": 5500, "Saibaba Colony": 5000, "Peelamedu": 4800,
    "Singanallur": 4200, "Ganapathy": 4000, "Ramanathapuram": 4600, "Town Hall": 5200,
    "Ukkadam": 3800, "Podanur": 3500, "Kuniyamuthur": 3600, "Sundarapuram": 3700,
    "Madukkarai": 3400, "Sulur": 3300, "Annur": 3200, "Pollachi": 3100, "Valparai": 2800,
    "Mettupalayam": 3000, "Karamadai": 2900, "Periyanaickenpalayam": 3100
}

# Property type multipliers
property_multipliers = {
    "Flat": 1.0, "Apartment": 1.1, "House": 1.2, "Villa": 1.5
}

# Generate 1000+ properties
num_properties = 1200
data = []

for i in range(1, num_properties + 1):
    location = random.choice(coimbatore_locations)
    property_type = random.choice(property_types)

    # Determine area based on property type
    if property_type == "Flat":
        area_sqft = random.randint(600, 1500)
        bedrooms = random.randint(1, 3)
        bathrooms = random.randint(1, 2)
    elif property_type == "Apartment":
        area_sqft = random.randint(800, 1800)
        bedrooms = random.randint(2, 4)
        bathrooms = random.randint(1, 3)
    elif property_type == "House":
        area_sqft = random.randint(1200, 2500)
        bedrooms = random.randint(2, 5)
        bathrooms = random.randint(2, 4)
    else:  # Villa
        area_sqft = random.randint(1500, 3500)
        bedrooms = random.randint(3, 6)
        bathrooms = random.randint(3, 5)

    # Calculate price
    base_price = location_base_prices.get(location, 4000)
    multiplier = property_multipliers.get(property_type, 1.0)
    price_per_sqft = base_price * multiplier * random.uniform(0.8, 1.2)  # Add variation
    price = int(price_per_sqft * area_sqft)
    price = round(price / 10000) * 10000  # Round to nearest 10k

    # Generate description
    descriptions = [
        f"Beautiful {bedrooms}BHK {property_type.lower()} in {location}",
        f"Spacious {bedrooms}BHK {property_type.lower()} with modern amenities",
        f"Well-maintained {bedrooms}BHK {property_type.lower()} in residential area",
        f"Family-friendly {bedrooms}BHK {property_type.lower()} with garden view",
        f"Peaceful {bedrooms}BHK {property_type.lower()} in developing area",
        f"Luxury {bedrooms}BHK {property_type.lower()} with city view",
        f"Affordable {bedrooms}BHK {property_type.lower()} near commercial area",
        f"Comfortable {bedrooms}BHK {property_type.lower()} in suburban area",
        f"Value for money {bedrooms}BHK {property_type.lower()} property",
        f"Modern {bedrooms}BHK {property_type.lower()} near educational institutions"
    ]
    description = random.choice(descriptions)

    data.append({
        'id': i,
        'location': location,
        'property_type': property_type,
        'area_sqft': area_sqft,
        'bedrooms': bedrooms,
        'bathrooms': bathrooms,
        'price': price,
        'description': description
    })

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('data/sample_data.csv', index=False)

print(f"Generated {len(df)} properties and saved to data/sample_data.csv")
print("Location distribution:")
print(df['location'].value_counts())
print("\nProperty type distribution:")
print(df['property_type'].value_counts())
print(f"\nPrice range: ₹{df['price'].min():,} - ₹{df['price'].max():,}")
print(f"Area range: {df['area_sqft'].min()} - {df['area_sqft'].max()} sq.ft")
