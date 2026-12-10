import pandas as pd

df = pd.read_csv('netflix_titles.csv')

print(df.head())
print(df.info())

df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print(df.columns)

print("Duplicates before :",df.duplicated().sum())
df = df.drop_duplicates()
print("Duplicates after :",df.duplicated().sum())

df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["date_added"] = pd.to_datetime(df["date_added"], errors='coerce')
df["rating"] = df["rating"].fillna("Not Rated")
df["duration"] = df["duration"].fillna("Unknown")
df = df.dropna(subset=["date_added", "rating", "duration"])

print("Missing values left :",df.isnull().sum())

df.to_csv("cleaned_netflix_titles.csv", index=False)
print("Saved cleaned_netflix_titles.csv!")


