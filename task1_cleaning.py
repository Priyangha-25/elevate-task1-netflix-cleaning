import pandas as pd

# 1️⃣ Load dataset
df = pd.read_csv("Netflix Movies and TV Shows.csv")

print("\n--- Shape Before Cleaning ---")
print(df.shape)

# 2️⃣ Check missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# 3️⃣ Handle missing values

## Fill text columns with "Unknown"
text_columns = ['director', 'cast', 'country', 'rating', 'duration']
for col in text_columns:
    df[col] = df[col].fillna("Unknown")

## Convert date_added → datetime (invalid = NaT)
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

## If release_year has missing values (rare), drop those rows
df = df.dropna(subset=['release_year'])

# 4️⃣ Remove duplicates
df = df.drop_duplicates()

# 5️⃣ Standardize text fields
df['type'] = df['type'].str.title()         # Movie / Tv Show
df['country'] = df['country'].str.title()   # Usa → Usa, India → India
df['director'] = df['director'].str.title()
df['cast'] = df['cast'].str.title()
df['listed_in'] = df['listed_in'].str.title()

# 6️⃣ Clean column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\n--- Shape After Cleaning ---")
print(df.shape)

# 7️⃣ Save cleaned dataset
df.to_csv("clean_data.csv", index=False)

print("\n🎉 Cleaned dataset saved as clean_data.csv")
