import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# --------------------------------
# Load cleaned dataset
# --------------------------------
df = pd.read_csv("netflix_data_analysis/netflix_titles.csv") 
print("Loaded cleaned dataset with shape:", df.shape)

# --------------------------------
# Load Seaborn style
# --------------------------------
sns.set(style="whitegrid")

# --------------------------------
# Movies vs TV Shows
# --------------------------------
plt.figure(figsize=(6,4))
sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("Netflix_movies_vs_tvshows.png")
plt.show()

# -------------------------
# Content added per year 
# -------------------------
df['year_added'] = pd.to_datetime(df['date_added'], errors='coerce').dt.year
plt.figure(figsize=(12,5))
sns.countplot(
    x='year_added', 
    data=df, 
    palette="Set3", 
    order=sorted(df['year_added'].dropna().unique())
)
plt.title("Netflix Content Added per Year")
plt.xlabel("Year Added")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('netflix_content_per_year.png')
plt.show()

# --------------------------
#Top 10 genres 
# --------------------------

genres = df['listed_in'].str.split(', ').explode()
top_genres = genres.value_counts().head(10)
plt.figure(figsize=(10,5))
sns.barplot(x=top_genres.values, y=top_genres.index, palette="coolwarm")
plt.title("Top 10 Netflix genres")
plt.xlabel("Count")
plt.ylabel("genre")
plt.tight_layout()
plt.savefig("netflix_top_genres.png")
plt.show()

# ---------------------------------
#Distribution of movie durations
# ----------------------------------
movie_durations = df[df['type'] == 'Movie'] ['duration_int'].dropna()
plt.figure(figsize=(8,4))
sns.histplot(movie_durations, bins=20, kde=True, color="skyblue")
plt.title("Distribution of movie Durations on Netflix")
plt.xlabel("Duration (minutes)")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("netflix_movie_durations.png")
plt.show()

print("All plots generated ans saved successfully")