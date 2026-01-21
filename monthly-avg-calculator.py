import os
import pandas as pd
import matplotlib.pyplot as plt

# Ask for Station Name
station_name = input("Enter the station name (e.g., 'Sundarijal'): ").strip()

# File paths
input_file_path = f'D:/College/7th Sem/Flood Modelling/Observed Data/{station_name}.xlsx'
output_folder_monthly = f'D:/College/7th Sem/Flood Modelling/Observed Data/Monthly/{station_name}'
os.makedirs(output_folder_monthly, exist_ok=True)  # Create folder if it doesn't exist

# Output file path
average_monthly_output_path = os.path.join(output_folder_monthly, f'{station_name}_monthly.csv')

# Check if file exists
if not os.path.exists(input_file_path):
    print(f"Error: File {input_file_path} not found!")
    exit()

# Read the Excel file
df_daily = pd.read_excel(input_file_path)

# Check for missing values
if df_daily['Precipitation(mm/day)'].isnull().sum() > 0:
    missing_count = df_daily['Precipitation(mm/day)'].isnull().sum()
    print(f"Warning: {missing_count} missing values found in 'Precipitation(mm/day)'. These rows will be removed.")

# Drop rows with missing precipitation values
df_daily = df_daily.dropna(subset=['Precipitation(mm/day)'])

# Convert 'Date' column to datetime format
df_daily['Date'] = pd.to_datetime(df_daily['Date'], errors='coerce')

# Handle missing or invalid dates
if df_daily['Date'].isnull().any():
    print("Warning: Some 'Date' values could not be converted. Check the data.")
    df_daily = df_daily.dropna(subset=['Date'])

# Extract year and month
df_daily['year'] = df_daily['Date'].dt.year
df_daily['month'] = df_daily['Date'].dt.month

# Sum daily precipitation for each month
monthly_totals = df_daily.groupby(['year', 'month'], as_index=False)['Precipitation(mm/day)'].sum()
monthly_totals.rename(columns={'Precipitation(mm/day)': 'total_precipitation (mm/month)'}, inplace=True)

# Compute average total monthly precipitation across all years
average_monthly_precipitation = monthly_totals.groupby('month', as_index=False)['total_precipitation (mm/month)'].mean()
average_monthly_precipitation.rename(columns={'total_precipitation (mm/month)': 'average_precipitation (mm/month)'}, inplace=True)

# Save to CSV
average_monthly_precipitation.to_csv(average_monthly_output_path, index=False)
print(f"Average monthly precipitation saved to {average_monthly_output_path}")

# Plot the average monthly precipitation
plt.figure(figsize=(10, 6))
plt.plot(
    average_monthly_precipitation['month'],
    average_monthly_precipitation['average_precipitation (mm/month)'],
    marker='o',
    linestyle='-',
    color='b',
    label=f'Observed Avg. Precipitation ({station_name})'
)

# Customize the plot
plt.title(f'Average Monthly Precipitation (Observed Data) - {station_name}', fontsize=16)
plt.xlabel('Month', fontsize=14)
plt.ylabel('Average Precipitation (mm/month)', fontsize=14)
plt.xticks(range(1, 13), fontsize=12)
plt.yticks(fontsize=12)
plt.grid(axis='both', linestyle='--', alpha=0.7)
plt.legend(fontsize=12)

# Save the graph
graph_output_path = os.path.join(output_folder_monthly, f'{station_name}_Observed_Average_Monthly_Precipitation_LineGraph.png')
plt.savefig(graph_output_path, dpi=300, bbox_inches='tight')
print(f"Graph saved to {graph_output_path}")

# Show the graph (optional)
plt.show()
