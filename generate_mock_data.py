import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_mock_dataco_dataset(num_rows=5000, output_path='DataCoSupplyChainDataset.csv'):
    np.random.seed(42)
    
    print(f"Generating {num_rows} rows of simulated DataCo Smart Supply Chain Dataset...")
    
    # 1. Base lists for categorical columns
    payment_types = ['DEBIT', 'TRANSFER', 'PAYMENT', 'CASH']
    shipping_modes = ['Standard Class', 'Second Class', 'First Class', 'Same Day']
    delivery_statuses = ['Late delivery', 'Advance shipping', 'Shipping on time', 'Shipping canceled']
    customer_segments = ['Consumer', 'Corporate', 'Home Office']
    
    categories = {
        'Apparel': ['Cardio Equipment', 'Cleats', 'Women\'s Apparel', 'Men\'s Footwear'],
        'Sports': ['Water Sports', 'Camping & Hiking', 'Fishing', 'Indoor Sports'],
        'Electronics': ['Computers', 'Cameras', 'Smart Phones', 'Video Games'],
        'Toys': ['Action Figures', 'Board Games', 'Puzzles'],
        'Books': ['Fiction', 'Non-Fiction', 'Textbooks'],
        'Furniture': ['Chairs', 'Tables', 'Beds'],
        'Outdoors': ['Bicycles', 'Tents', 'Kayaks']
    }
    category_list = list(categories.keys())
    
    departments = {
        'Apparel': 'Apparel',
        'Sports': 'Fitness',
        'Electronics': 'Technology',
        'Toys': 'Discs',
        'Books': 'Education',
        'Furniture': 'Home',
        'Outdoors': 'Outdoors'
    }
    
    markets = ['Pacific Asia', 'USCA', 'Europe', 'LATAM', 'Africa']
    
    market_countries = {
        'Pacific Asia': ['India', 'China', 'Australia', 'Japan', 'Singapore'],
        'USCA': ['United States', 'Canada'],
        'Europe': ['Germany', 'France', 'United Kingdom', 'Italy', 'Spain'],
        'LATAM': ['Brazil', 'Mexico', 'Colombia', 'Argentina', 'Peru'],
        'Africa': ['South Africa', 'Egypt', 'Nigeria', 'Kenya', 'Morocco']
    }
    
    market_cities = {
        'Pacific Asia': ['Tokyo', 'Beijing', 'Mumbai', 'Sydney', 'Singapore'],
        'USCA': ['New York', 'Los Angeles', 'Chicago', 'Toronto', 'Vancouver'],
        'Europe': ['London', 'Berlin', 'Paris', 'Rome', 'Madrid'],
        'LATAM': ['Sao Paulo', 'Mexico City', 'Bogota', 'Buenos Aires', 'Lima'],
        'Africa': ['Cairo', 'Johannesburg', 'Lagos', 'Nairobi', 'Casablanca']
    }

    customer_states = ['CA', 'NY', 'TX', 'FL', 'IL', 'PA', 'OH', 'MI', 'GA', 'NC']
    customer_cities = ['Los Angeles', 'New York', 'Houston', 'Miami', 'Chicago', 'Philadelphia', 'Columbus', 'Detroit', 'Atlanta', 'Charlotte']
    
    order_statuses = ['COMPLETE', 'PENDING', 'CLOSED', 'PENDING_PAYMENT', 'PROCESSING', 'SUSPECTED_FRAUD', 'ON_HOLD', 'CANCELED', 'PAYMENT_REVIEW']

    # 2. Pre-generate common attributes
    types = np.random.choice(payment_types, num_rows, p=[0.38, 0.28, 0.22, 0.12])
    cust_segments = np.random.choice(customer_segments, num_rows, p=[0.52, 0.30, 0.18])
    
    # 3. Create raw lists for building the DataFrame
    data = []
    
    start_date = datetime(2015, 1, 1)
    end_date = datetime(2018, 12, 31)
    date_range_days = (end_date - start_date).days
    
    for i in range(num_rows):
        # IDs
        order_id = 10000 + i
        customer_id = 20000 + np.random.randint(1, 1500)
        category_id = np.random.randint(1, 50)
        department_id = np.random.randint(1, 10)
        order_item_id = 50000 + i
        product_card_id = 100 + np.random.randint(1, 100)
        
        # Payment details
        pay_type = types[i]
        
        # Dates
        random_days = np.random.randint(0, date_range_days)
        order_date = start_date + timedelta(days=random_days, hours=np.random.randint(0, 24), minutes=np.random.randint(0, 60))
        
        # Shipping Mode & Real/Scheduled shipping days
        ship_mode = np.random.choice(shipping_modes, p=[0.55, 0.22, 0.18, 0.05])
        
        if ship_mode == 'Same Day':
            scheduled_days = 0
            real_days = np.random.choice([0, 1, 2], p=[0.80, 0.15, 0.05]) # High chance of on-time/early
        elif ship_mode == 'First Class':
            scheduled_days = 1
            real_days = np.random.choice([1, 2, 3], p=[0.75, 0.20, 0.05])
        elif ship_mode == 'Second Class':
            scheduled_days = 2
            real_days = np.random.choice([2, 3, 4, 5], p=[0.70, 0.20, 0.08, 0.02])
        else: # Standard Class
            scheduled_days = 4
            real_days = np.random.choice([3, 4, 5, 6, 7], p=[0.10, 0.60, 0.20, 0.08, 0.02])
            
        shipping_date = order_date + timedelta(days=int(real_days))
        
        # Determine Delivery Status & Late delivery risk
        # Canceled status (about 2%)
        is_canceled = np.random.rand() < 0.02
        if is_canceled:
            order_status = 'CANCELED'
            delivery_status = 'Shipping canceled'
            late_risk = 0
        else:
            order_status = np.random.choice(order_statuses[:-1], p=[0.45, 0.15, 0.15, 0.10, 0.08, 0.04, 0.02, 0.01])
            if real_days > scheduled_days:
                delivery_status = 'Late delivery'
                late_risk = 1
            elif real_days == scheduled_days:
                delivery_status = 'Shipping on time'
                late_risk = 0
            else:
                delivery_status = 'Advance shipping'
                late_risk = 0
                
        # Products & Categories
        cat_name = np.random.choice(category_list)
        prod_name = np.random.choice(categories[cat_name])
        dept_name = departments[cat_name]
        
        # Financials
        prod_price = round(float(np.random.uniform(15.0, 350.0)), 2)
        quantity = int(np.random.choice([1, 2, 3, 4, 5], p=[0.70, 0.18, 0.07, 0.03, 0.02]))
        sales = round(prod_price * quantity, 2)
        
        # Discount logic
        discount_rate = float(np.random.choice([0.0, 0.05, 0.10, 0.15, 0.20, 0.25], p=[0.40, 0.15, 0.15, 0.15, 0.10, 0.05]))
        discount = round(sales * discount_rate, 2)
        sales_per_customer = round(sales - discount, 2) # Sales per customer is net sales
        
        # Profit ratio and profit
        # Late shipping is slightly less profitable due to refunds/returns
        profit_ratio_mean = 0.15 if delivery_status != 'Late delivery' else 0.05
        profit_ratio = float(np.clip(np.random.normal(profit_ratio_mean, 0.25), -0.5, 0.5))
        benefit_per_order = round(sales_per_customer * profit_ratio, 2)
        
        # Customer Demographics
        cust_state_idx = np.random.randint(0, len(customer_states))
        cust_state = customer_states[cust_state_idx]
        cust_city = customer_cities[cust_state_idx]
        cust_zip = f"{10000 + np.random.randint(100, 99999):05d}"
        
        cust_fname = np.random.choice(['John', 'Mary', 'David', 'Sarah', 'James', 'Patricia', 'Robert', 'Linda', 'Michael', 'Barbara'])
        cust_lname = np.random.choice(['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Miller', 'Davis', 'Garcia', 'Rodriguez', 'Wilson'])
        cust_email = f"{cust_fname.lower()}.{cust_lname.lower()}@datacomail.com"
        cust_password = "XXXXXXXXXXXXX" # Simulated encrypted pwd
        
        # Destination Markets & Geography
        market = np.random.choice(markets, p=[0.25, 0.20, 0.25, 0.20, 0.10])
        order_country = np.random.choice(market_countries[market])
        order_city = np.random.choice(market_cities[market])
        order_region = f"{market} Region"
        order_state = f"{order_country} State"
        
        # Geolocation (Customer)
        latitude = float(round(np.random.uniform(-40.0, 60.0), 6))
        longitude = float(round(np.random.uniform(-120.0, 140.0), 6))
        
        # Assemble standard Row
        row = {
            'Type': pay_type,
            'Days for shipping (real)': int(real_days),
            'Days for shipment (scheduled)': int(scheduled_days),
            'Benefit per order': float(benefit_per_order),
            'Sales per customer': float(sales_per_customer),
            'Delivery Status': delivery_status,
            'Late_delivery_risk': int(late_risk),
            'Category Id': int(category_id),
            'Category Name': cat_name,
            'Customer City': cust_city,
            'Customer Country': 'EE. UU.', # Kaggle standard representation of USA
            'Customer Email': cust_email,
            'Customer Fname': cust_fname,
            'Customer Id': int(customer_id),
            'Customer Lname': cust_lname,
            'Customer Password': cust_password,
            'Customer Segment': cust_segments[i],
            'Customer State': cust_state,
            'Customer Street': f"{np.random.randint(100, 9999)} Main St",
            'Customer Zipcode': cust_zip,
            'Department Id': int(department_id),
            'Department Name': dept_name,
            'Latitude': latitude,
            'Longitude': longitude,
            'Market': market,
            'Order City': order_city,
            'Order Country': order_country,
            'Order Customer Id': int(customer_id),
            'Order Date (DateOrders)': order_date.strftime('%m/%d/%Y %H:%M'), # Kaggle standard representation
            'Order Id': int(order_id),
            'Order Item Cardprod Id': int(product_card_id),
            'Order Item Discount': float(discount),
            'Order Item Discount Rate': float(discount_rate),
            'Order Item Id': int(order_item_id),
            'Order Item Product Price': float(prod_price),
            'Order Item Profit Ratio': float(round(profit_ratio, 2)),
            'Order Item Quantity': int(quantity),
            'Sales': float(sales),
            'Order Item Total': float(sales_per_customer),
            'Order Profit Per Order': float(benefit_per_order),
            'Order Region': order_region,
            'Order State': order_state,
            'Order Status': order_status,
            'Product Card Id': int(product_card_id),
            'Product Category Id': int(category_id),
            'Product Description': np.nan, # Often missing in actual dataset
            'Product Image': f"http://images.com/prod_{product_card_id}.jpg",
            'Product Name': prod_name,
            'Product Price': float(prod_price),
            'Product Status': 0,
            'Shipping date (DateOrders)': shipping_date.strftime('%m/%d/%Y %H:%M'),
            'Shipping Mode': ship_mode
        }
        data.append(row)
        
    df = pd.DataFrame(data)
    
    # Save to CSV
    df.to_csv(output_path, index=False)
    print(f"Dataset successfully created and saved to: {output_path}")
    print(f"Dataset shape: {df.shape}")
    print("\nSample Columns & Data types:")
    print(df[['Type', 'Days for shipping (real)', 'Days for shipment (scheduled)', 'Late_delivery_risk', 'Delivery Status', 'Sales', 'Benefit per order']].head(3))
    
if __name__ == '__main__':
    generate_mock_dataco_dataset()
