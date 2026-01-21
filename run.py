import os
import pandas as pd
from clean_transactions import clean_transactions

input_folder = 'input'
output_folder = 'output'

# Make sure output folder exists
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Process all CSV files in input folder
for filename in os.listdir(input_folder):
    if filename.endswith('.csv'):
        input_path = os.path.join(input_folder, filename)
        df = pd.read_csv(input_path)
        df_clean = clean_transactions(df)
        output_path = os.path.join(output_folder, f'cleaned_{filename}')
        df_clean.to_csv(output_path, index=False)
        print(f'✅ Processed: {filename}')
        
        # --- Generate Summary Metrics ---
summary_folder = 'output/summary'
if not os.path.exists(summary_folder):
    os.makedirs(summary_folder)

# 1️⃣ Total revenue
total_revenue = df_clean['Total Spent'].sum()
print(f"Total Revenue: {total_revenue}")

# 2️⃣ Revenue by Item
revenue_by_item = df_clean.groupby('Item')['Total Spent'].sum().sort_values(ascending=False)
revenue_by_item.to_csv(os.path.join(summary_folder, f'revenue_by_item_{filename}'), index=True)

# 3️⃣ Payment Method Distribution
payment_distribution = df_clean['Payment Method'].value_counts()
payment_distribution.to_csv(os.path.join(summary_folder, f'payment_distribution_{filename}'), index=True)

# 4️⃣ Monthly Revenue Trend
monthly_revenue = (
    df_clean.dropna(subset=['Transaction Date'])
            .set_index('Transaction Date')
            .resample('MS')['Total Spent']
            .sum()
)
monthly_revenue.to_csv(os.path.join(summary_folder, f'monthly_revenue_{filename}'), index=True)

print(f"📊 Summary metrics saved for: {filename}")

