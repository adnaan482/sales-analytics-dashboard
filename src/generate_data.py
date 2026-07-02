import os
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_sales_data(num_rows=8000, seed=42):
    # Set seed for reproducibility
    np.random.seed(seed)
    random.seed(seed)

    # Categories and Sub-categories mapping
    category_map = {
        "Technology": ["Phones", "Accessories", "Copiers", "Machines"],
        "Furniture": ["Chairs", "Bookcases", "Furnishings", "Tables"],
        "Office Supplies": ["Paper", "Binders", "Storage", "Appliances", "Art", "Envelopes", "Fasteners", "Labels", "Supplies"]
    }
    
    # Sub-category pricing guides (average unit price)
    price_guides = {
        "Phones": (150, 900),
        "Accessories": (20, 150),
        "Copiers": (400, 2000),
        "Machines": (300, 1500),
        "Chairs": (100, 450),
        "Bookcases": (80, 350),
        "Furnishings": (10, 80),
        "Tables": (150, 600),
        "Paper": (5, 25),
        "Binders": (2, 40),
        "Storage": (30, 200),
        "Appliances": (50, 300),
        "Art": (3, 30),
        "Envelopes": (2, 15),
        "Fasteners": (1, 10),
        "Labels": (2, 15),
        "Supplies": (5, 80)
    }

    # Base margins for each sub-category
    margin_guides = {
        "Phones": 0.15,
        "Accessories": 0.25,
        "Copiers": 0.35,
        "Machines": 0.08,
        "Chairs": 0.12,
        "Bookcases": 0.05,
        "Furnishings": 0.20,
        "Tables": -0.05,  # Tables are often loss leaders
        "Paper": 0.40,
        "Binders": 0.35,
        "Storage": 0.15,
        "Appliances": 0.20,
        "Art": 0.30,
        "Envelopes": 0.35,
        "Fasteners": 0.40,
        "Labels": 0.35,
        "Supplies": 0.10
    }

    # Geographies
    regions = {
        "East": [("New York", "NY"), ("Massachusetts", "MA"), ("Pennsylvania", "PA"), ("New Jersey", "NJ"), ("Ohio", "OH")],
        "West": [("California", "CA"), ("Washington", "WA"), ("Oregon", "OR"), ("Arizona", "AZ"), ("Colorado", "CO")],
        "Central": [("Texas", "TX"), ("Illinois", "IL"), ("Michigan", "MI"), ("Indiana", "IN"), ("Wisconsin", "WI")],
        "South": [("Florida", "FL"), ("Georgia", "GA"), ("North Carolina", "NC"), ("Virginia", "VA"), ("Tennessee", "TN")]
    }

    segments = ["Consumer", "Corporate", "Home Office"]
    ship_modes = ["Standard Class", "Second Class", "First Class", "Same Day"]

    # Generate customer list
    num_customers = 500
    customers = []
    first_names = ["John", "Jane", "Robert", "Mary", "Michael", "Linda", "William", "Elizabeth", "David", "Barbara", 
                   "Richard", "Susan", "Joseph", "Jessica", "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez", 
                  "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin"]
    
    for i in range(1, num_customers + 1):
        cust_id = f"CS-{10000 + i}"
        cust_name = f"{random.choice(first_names)} {random.choice(last_names)}"
        segment = random.choices(segments, weights=[0.5, 0.3, 0.2])[0]
        customers.append((cust_id, cust_name, segment))

    # Order timeline
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2026, 6, 30)
    delta_days = (end_date - start_date).days

    data = []

    # Generate rows
    for i in range(num_rows):
        # Time seasonality (more sales on weekends, high sales in Nov/Dec, growth year over year)
        day_offset = random.randint(0, delta_days)
        order_date = start_date + timedelta(days=day_offset)
        
        # Add weights based on month (Nov/Dec peak, Jan dip)
        month = order_date.month
        year_factor = 1 + (order_date.year - 2023) * 0.15  # 15% YoY growth
        
        month_weights = {1: 0.6, 2: 0.6, 3: 0.8, 4: 0.8, 5: 0.9, 6: 0.9, 7: 0.8, 8: 0.9, 9: 1.1, 10: 1.0, 11: 1.5, 12: 1.7}
        weight = month_weights[month] * year_factor
        
        # Decide if we skip generating based on weights to create seasonality
        if random.random() > (weight / 2.0):
            # Try another date
            day_offset = random.randint(0, delta_days)
            order_date = start_date + timedelta(days=day_offset)
            month = order_date.month

        # Ship mode
        ship_mode = random.choices(ship_modes, weights=[0.6, 0.2, 0.15, 0.05])[0]
        ship_delay = {"Standard Class": random.randint(4, 7), 
                      "Second Class": random.randint(3, 5), 
                      "First Class": random.randint(1, 3), 
                      "Same Day": 0}[ship_mode]
        ship_date = order_date + timedelta(days=ship_delay)

        # Customer selection
        cust_id, cust_name, segment = random.choice(customers)

        # Geography selection
        region = random.choice(list(regions.keys()))
        state, state_code = random.choice(regions[region])
        city_names = {
            "NY": ["New York City", "Buffalo", "Rochester"],
            "MA": ["Boston", "Worcester", "Springfield"],
            "PA": ["Philadelphia", "Pittsburgh", "Allentown"],
            "NJ": ["Newark", "Jersey City", "Paterson"],
            "OH": ["Columbus", "Cleveland", "Cincinnati"],
            "CA": ["Los Angeles", "San Francisco", "San Diego", "San Jose", "Sacramento"],
            "WA": ["Seattle", "Spokane", "Tacoma"],
            "OR": ["Portland", "Salem", "Eugene"],
            "AZ": ["Phoenix", "Tucson", "Mesa"],
            "CO": ["Denver", "Colorado Springs", "Aurora"],
            "TX": ["Houston", "San Antonio", "Dallas", "Austin", "Fort Worth"],
            "IL": ["Chicago", "Aurora", "Rockford"],
            "MI": ["Detroit", "Grand Rapids", "Warren"],
            "IN": ["Indianapolis", "Fort Wayne", "Evansville"],
            "WI": ["Milwaukee", "Madison", "Green Bay"],
            "FL": ["Miami", "Tampa", "Orlando", "Jacksonville"],
            "GA": ["Atlanta", "Augusta", "Columbus"],
            "NC": ["Charlotte", "Raleigh", "Greensboro"],
            "VA": ["Virginia Beach", "Norfolk", "Richmond"],
            "TN": ["Nashville", "Memphis", "Knoxville"]
        }
        city = random.choice(city_names[state_code])

        # Product selection
        category = random.choice(list(category_map.keys()))
        sub_category = random.choice(category_map[category])
        
        # Product details
        prod_id = f"{category[:3].upper()}-{sub_category[:2].upper()}-{random.randint(10000000, 99999999)}"
        prod_names = {
            "Phones": ["iPhone 15", "Samsung Galaxy S24", "Google Pixel 8", "OnePlus 12", "Moto G Power", "Nokia G310"],
            "Accessories": ["Wireless Mouse", "Mechanical Keyboard", "USB-C Hub", "Laptop Stand", "Bluetooth Headset", "Webcam HD"],
            "Copiers": ["Canon ImageRunner", "HP LaserJet Enterprise", "Xerox Altalink", "Brother Monochrome Copier"],
            "Machines": ["3D Printer Pro", "Heavy Duty Paper Shredder", "Barcode Scanner", "Laminating Machine"],
            "Chairs": ["Ergonomic Office Chair", "Leather Executive Chair", "Mesh Task Chair", "Stacking Conference Chair"],
            "Bookcases": ["5-Shelf Wood Bookcase", "Metal Frame Bookshelf", "Corner Display Cabinet", "Modular Cubby Organizer"],
            "Furnishings": ["LED Desk Lamp", "Anti-Fatigue Floor Mat", "Desk Organizer Set", "Wall Clock", "Waste Basket"],
            "Tables": ["Conference Table", "Adjustable Standing Desk", "Computer Desk", "Folding Training Table"],
            "Paper": ["Multipurpose Copy Paper", "Premium Cardstock", "Notebook Paper", "Sticky Notes Pack"],
            "Binders": ["3-Ring View Binder", "Heavy Duty D-Ring Binder", "Report Cover Folder", "Sheet Protectors Pack"],
            "Storage": ["Plastic Storage Bin", "File Storage Box", "3-Drawer Mobile File Cabinet", "Heavy Duty Shelving Unit"],
            "Appliances": ["Compact Refrigerator", "Microwave Oven", "Electric Kettle", "Air Purifier", "Office Coffee Maker"],
            "Art": ["Colored Pencils Set", "Dry Erase Markers", "Watercolor Paint Kit", "Sketch Pad", "Scissors & Tape Set"],
            "Envelopes": ["Catalog Envelopes", "Self-Seal Mailing Envelopes", "Bubble Mailers Pack", "Security Tint Envelopes"],
            "Fasteners": ["Paper Clips Tub", "Rubber Bands Assortment", "Push Pins Jar", "Binder Clips Tub"],
            "Labels": ["Address Labels Roll", "File Folder Labels", "Shipping Labels Sheet", "Color Coding Dots"],
            "Supplies": ["Heavy Duty Stapler", "3-Hole Punch", "Guillotine Paper Trimmer", "Adhesive Tape Dispenser"]
        }
        product_name = random.choice(prod_names[sub_category])

        # Financial Calculations
        quantity = random.randint(1, 8)
        base_price = round(random.uniform(*price_guides[sub_category]), 2)
        
        # Discounts: heavily weight towards 0.0, with some 0.1, 0.2, and rare 0.5+
        discount = random.choices([0.0, 0.1, 0.15, 0.2, 0.3, 0.5], weights=[0.6, 0.15, 0.1, 0.08, 0.05, 0.02])[0]
        
        sales = round((base_price * quantity) * (1 - discount), 2)
        
        # Profit margin modified by discount (higher discount = lower profit or loss)
        base_margin = margin_guides[sub_category]
        actual_margin = base_margin - discount  # If discount exceeds margin, it's negative profit
        
        # Add small random noise to profit margin
        actual_margin += random.uniform(-0.05, 0.05)
        
        # Calculate profit
        cost = base_price * quantity * (1 - base_margin)
        profit = round(sales - cost, 2)

        order_id = f"CA-{order_date.year}-{random.randint(100000, 999999)}"

        data.append({
            "Order ID": order_id,
            "Order Date": order_date.strftime("%Y-%m-%d"),
            "Ship Date": ship_date.strftime("%Y-%m-%d"),
            "Ship Mode": ship_mode,
            "Customer ID": cust_id,
            "Customer Name": cust_name,
            "Segment": segment,
            "Region": region,
            "State": state,
            "City": city,
            "Product ID": prod_id,
            "Category": category,
            "Sub-Category": sub_category,
            "Product Name": product_name,
            "Sales": sales,
            "Quantity": quantity,
            "Discount": discount,
            "Profit": profit
        })

    df = pd.DataFrame(data)
    
    # Sort by order date
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df = df.sort_values('Order Date').reset_index(drop=True)
    df['Order Date'] = df['Order Date'].dt.strftime('%Y-%m-%d')
    
    return df

if __name__ == "__main__":
    raw_data_dir = os.path.join("data", "raw")
    os.makedirs(raw_data_dir, exist_ok=True)
    
    output_path = os.path.join(raw_data_dir, "sales_data.csv")
    print(f"Generating synthetic sales data...")
    df_sales = generate_sales_data(num_rows=10000)
    df_sales.to_csv(output_path, index=False)
    print(f"Dataset generated successfully! Saved {len(df_sales)} rows to '{output_path}'")
    print("\nDataset Info:")
    print(df_sales.info())
    print("\nSample Data:")
    print(df_sales.head(3))
