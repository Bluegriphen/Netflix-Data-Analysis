import pandas as pd


# -----------------------------
# Load dataset
# -----------------------------
df = pd.read_csv("netflix_data_analysis/netflix_titles.csv")
print("Dataset shape:", df.shape)

# -----------------------------
# Check duplicates
# -----------------------------
print("Duplicate rows:", df.duplicated().sum())

# -----------------------------
# Handle missing values
# -----------------------------
# Fill categorical missing values with 'Unknown'
df['director'] = df['director'].fillna("Unknown")
df['cast'] = df['cast'].fillna("Unknown")
df['country'] = df['country'].fillna("Unknown")
df['rating'] = df['rating'].fillna("Not Rated")
df['duration'] = df['duration'].fillna("Unknown")
df['date_added'] = df['date_added'].fillna("Unknown") 



print("\nMissing values after cleaning:")
print(df.isnull().sum())

# -----------------------------
# Convert datatypes
# -----------------------------
df['show_id'] = df['show_id'].astype(str)

# Split 'duration' into numeric and unit (e.g., 90 min or 3 Seasons)
df['duration_int'] = df['duration_int'].fillna(0).astype(int)
df['duration_unit'] = df['duration_unit'].fillna("Unknown")

# -----------------------------
# Final datatypes check
# -----------------------------
print("\nData types after conversion:")
print(df.dtypes)

df.to_csv("netflix_data_analysis/netflix_titles.csv", index=False)
print("Cleaned data saved!")

