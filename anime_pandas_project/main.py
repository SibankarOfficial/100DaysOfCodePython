import pandas as pd

data = pd.read_csv("anime.csv")
df = pd.DataFrame(data)

# Make a new column for episode count

# Make a new column for timestamp

# Which anime has the highest score?

# Give me the top 5 highest-scoring anime

# Which anime has the highest episode count?

# Animes with the top 5 episode counts

# Which is the longest-running anime?


print(df.loc[0]["Title"])