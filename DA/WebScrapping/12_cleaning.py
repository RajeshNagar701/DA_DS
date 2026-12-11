"""

Why Do We Need Data Cleaning?
When we scrape data from websites or APIs, the extracted data is not always perfect.
It may contain:
Missing values.
Duplicate records.
Extra spaces.
Incorrect data types.
Invalid prices or dates.
Unwanted HTML characters.
Inconsistent text formatting.


"""

import pandas as pd

# Step 1 – Create Raw Scraped Dataset

data = {
    "Product": [
        " Laptop ",
        "Mobile",
        "Laptop",
        "Headphones",
        "Keyboard",
        "Mouse"
    ],

    "Price": [
        "₹50000",
        "25000",
        "₹50000",
        None,
        "1500",
        "Invalid"
    ],

    "Rating": [
        4.5,
        None,
        4.5,
        4.0,
        3.5,
        None
    ],

    "Category": [
        "Electronics",
        "Electronics",
        "Electronics",
        "Accessories",
        "Electronics",
        "Accessories"
    ]
}

df = pd.DataFrame(data)

print("Raw Dataset:")
print(df)


# Step 2 – Check Dataset Information
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

# Step 3 – Remove Extra Spaces
df["Product"] = df["Product"].str.strip()
df["Category"] = df["Category"].str.strip()



# Step 4 – Clean Price Column
df["Price"] = df["Price"].str.replace(    "₹", "", regex=False)
df["Price"] = pd.to_numeric(    df["Price"],    errors="coerce")



# Step 5 – Remove Duplicate Records
df = df.drop_duplicates()



# Step 6 – Handle Missing Values
df["Price"] = df["Price"].fillna(    df["Price"].median())
df["Rating"] = df["Rating"].fillna(    df["Rating"].mean())



# Step 7 – Save Cleaned Dataset
df.to_csv("products_cleaned.csv", index=False)
df.to_excel("products_cleaned.xlsx", index=False)
df.to_json(    "products_cleaned.json",    orient="records",    indent=4)
print("All files saved successfully!")



# Step 8 – Display Final Cleaned Dataset
print("\nFinal Cleaned Dataset:")
print(df)
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())