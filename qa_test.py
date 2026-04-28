import pandas as pd

# load dataset
df = pd.read_csv("data.csv")

print("QA testing started...\n")

# 1. check missing values
missing_values = df.isnull().sum().sum()
if missing_values == 0:
    print("No missing values found")
else:
    print(f"Missing values found: {missing_values}")

# 2. check duplicate records
duplicate_rows = df.duplicated().sum()
if duplicate_rows == 0:
    print("No duplicate records")
else:
    print(f"Duplicate rows: {duplicate_rows}")

# 3. validate transaction amount
invalid_amounts = df[df['amount'] <= 0]

if len(invalid_amounts) == 0:
    print("All transaction amounts are valid")
else:
    print(f"Invalid transaction amounts found: {len(invalid_amounts)}")
    print("Sample invalid records:")
    print(invalid_amounts.head())

# 4. validate fraud column
if df['isFraud'].isin([0, 1]).all():
    print("Fraud column values are correct")
else:
    print("Unexpected values found in fraud column")

# 5. check transaction type
empty_type = df['type'].isnull().sum()
if empty_type == 0:
    print("Transaction type column is clean")
else:
    print(f"Empty values in transaction type: {empty_type}")
    
print("\nTotal Records:", len(df))    

print("\nQA testing completed")