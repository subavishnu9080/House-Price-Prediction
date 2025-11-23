import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

# Create a new folder for graphs if it doesn't exist
graphs_dir = 'graphs'
if not os.path.exists(graphs_dir):
    os.makedirs(graphs_dir)

# Load the dataset
df = pd.read_csv('data/sample_data.csv')

# Set up the plotting style
plt.style.use('default')
fig_size = (12, 8)

# 1. Property Type Distribution (Pie Chart)
plt.figure(figsize=fig_size)
property_counts = df['property_type'].value_counts()
plt.pie(property_counts.values, labels=property_counts.index, autopct='%1.1f%%', startangle=90)
plt.title('Distribution of Property Types in Coimbatore')
plt.savefig(f'{graphs_dir}/property_type_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# 2. Average Price by Location (Bar Chart)
plt.figure(figsize=fig_size)
avg_price_by_location = df.groupby('location')['price'].mean().sort_values(ascending=False)
plt.bar(avg_price_by_location.index, avg_price_by_location.values)
plt.title('Average Property Price by Location in Coimbatore')
plt.xlabel('Location')
plt.ylabel('Average Price (₹)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig(f'{graphs_dir}/avg_price_by_location.png', dpi=300, bbox_inches='tight')
plt.close()

# 3. Price vs Area Scatter Plot
plt.figure(figsize=fig_size)
colors = {'Flat': 'blue', 'Apartment': 'green', 'House': 'red', 'Villa': 'purple'}
for prop_type in df['property_type'].unique():
    subset = df[df['property_type'] == prop_type]
    plt.scatter(subset['area_sqft'], subset['price'], c=colors.get(prop_type, 'black'), label=prop_type, alpha=0.6)
plt.title('Property Price vs Area (sq.ft) by Type')
plt.xlabel('Area (sq.ft)')
plt.ylabel('Price (₹)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(f'{graphs_dir}/price_vs_area.png', dpi=300, bbox_inches='tight')
plt.close()

# 4. Price Distribution Histogram
plt.figure(figsize=fig_size)
plt.hist(df['price'], bins=20, edgecolor='black', alpha=0.7)
plt.title('Distribution of Property Prices in Coimbatore')
plt.xlabel('Price (₹)')
plt.ylabel('Number of Properties')
plt.axvline(df['price'].mean(), color='red', linestyle='--', label=f'Mean: ₹{df["price"].mean():,.0f}')
plt.legend()
plt.tight_layout()
plt.savefig(f'{graphs_dir}/price_distribution.png', dpi=300, bbox_inches='tight')
plt.close()

# 5. Bedrooms vs Bathrooms Heatmap
bedroom_bathroom_counts = df.groupby(['bedrooms', 'bathrooms']).size().unstack(fill_value=0)
plt.figure(figsize=fig_size)
im = plt.imshow(bedroom_bathroom_counts, cmap='YlOrRd', aspect='auto')
plt.colorbar(im)
plt.title('Property Count by Bedrooms and Bathrooms')
plt.xlabel('Bathrooms')
plt.ylabel('Bedrooms')
plt.xticks(range(len(bedroom_bathroom_counts.columns)), bedroom_bathroom_counts.columns)
plt.yticks(range(len(bedroom_bathroom_counts.index)), bedroom_bathroom_counts.index)
for i in range(len(bedroom_bathroom_counts.index)):
    for j in range(len(bedroom_bathroom_counts.columns)):
        plt.text(j, i, bedroom_bathroom_counts.iloc[i, j], ha='center', va='center', color='white')
plt.tight_layout()
plt.savefig(f'{graphs_dir}/bedrooms_bathrooms_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()

# 6. Top 10 Locations by Property Count (Bar Chart)
plt.figure(figsize=fig_size)
location_counts = df['location'].value_counts().head(10)
plt.barh(location_counts.index, location_counts.values)
plt.title('Top 10 Locations by Number of Properties')
plt.xlabel('Number of Properties')
plt.tight_layout()
plt.savefig(f'{graphs_dir}/top_locations.png', dpi=300, bbox_inches='tight')
plt.close()

print(f"Generated 6 graphs and saved them to the '{graphs_dir}' folder.")
print("Graphs created:")
print("- property_type_distribution.png")
print("- avg_price_by_location.png")
print("- price_vs_area.png")
print("- price_distribution.png")
print("- bedrooms_bathrooms_heatmap.png")
print("- top_locations.png")
