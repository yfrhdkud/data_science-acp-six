import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.read_csv("IMDB Dataset.csv")
h_df = df.head(10)
top_directors = df["Director"].value_counts().head(10).index

print(df.head(10))

sns.jointplot(x = "IMDB_Rating", y = "Runtime", data=df, kind="hex")
plt.show()

sns.countplot(x="Director", data=df[df["Director"].isin(top_directors)])
plt.show()

sns.histplot(df["IMDB_Rating"], bins=20, kde=True)
plt.show()

sns.boxplot(x="Genre", y="IMDB_Rating", data=df)
plt.show()

sns.barplot(x = "Genre",y = "IMDB_Rating", data = h_df )
plt.show()

