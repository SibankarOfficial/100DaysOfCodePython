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


def extract_episodes(title):
    episode = ""
    is_extract = False
    for i in title:
        if i == ")":
            is_extract = False
            return episode
        if is_extract == True:
            episode += i
        
        if i == "(":
            is_extract = True
        

df["Episodes"] = df["Title"].apply(extract_episodes)
        
df["Episodes"] = df["Episodes"].str.replace(" eps","")
df["Episodes"] = df["Episodes"].astype(int)

print(type(df.loc[1]["Episodes"]))
            
