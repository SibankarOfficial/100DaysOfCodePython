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

def extract_timestamp(title):
    timestamp = ""
    is_extract = False
    for i in range(len(title)):
        if title[i] == ")":
            for j in range(i+1,i+20):
                is_extract = True
                timestamp += title[j]
            return timestamp

            
        

df["Episodes"] = df["Title"].apply(extract_episodes)
df["Timestamp"] = df["Title"].apply(extract_timestamp)
        
df["Episodes"] = df["Episodes"].str.replace(" eps","")
df["Episodes"] = df["Episodes"].astype(int)
highest_score = df[df["Score"] == df["Score"].max()]
highest_episodes = df.nlargest(1,"Episodes")
top_5 = df.head()

#sort
sorted_episodes = df.sort_values("Episodes",ascending=False).head()

top_five_episodes = df.nlargest(5, "Episodes")

df[["start","end"]]=df["Timestamp"].str.split(" - ", expand=True)
df["start"] = pd.to_datetime(df["start"])
df["end"] = pd.to_datetime(df["end"])
df["duration"] = (df["end"].dt.year - df["start"].dt.year) * 12 + (df["end"].dt.month - df["start"].dt.month)
print(df[df["duration"] == df["duration"].max()])
print(sorted_episodes)


            
