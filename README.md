# Predictive-Analysis

# Let's load our data and look at it

# Step 1: Import pandas - a tool for working with spreadsheet-like data
import pandas as pd

# Step 2: Read our CSV file
# Think of this like: "Hey pandas, open that CSV file and store it in a variable called 'data'"
data = pd.read_csv('equipment_data.csv')

# Step 3: Show me the first 5 rows
print("Here are the first 5 rows of data:")
print(data.head())

# Step 4: Show me basic information
print("\nBasic information about our data:")
print(data.info())

# Step 5: Show me statistics
print("\nStatistics about our data:")
print(data.describe())
