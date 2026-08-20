import pandas as pd
df=pd.read_csv("../data/Google_data.csv")
print("First 5 rows:",df.head()); print("Last 5 rows:",df.tail()); df.info(); print("Summary:",df.describe(include="all"))
df["Rating"]=df["Rating"].fillna(df["Rating"].mean()); df["Rating_Double"]=df["Rating"]*2
series=df["Rating"]; print("Series + 1:",series+1)
filtered=df[(df["Rating"]>4)&(df["Reviews"]<300000)]; print("Filtered:",filtered)
print("Grouped mean:",df.groupby("Category")["Rating"].mean()); print("Sorted:",df.sort_values("Rating",ascending=False)); print("Masked:",df[df["Rating"]>df["Rating"].median()])
df=pd.concat([df,df.iloc[[0]]],ignore_index=True).drop_duplicates().dropna(); subset=df[["App","Rating"]]; subset.to_csv("filtered_data.csv",index=False)
print("Sum:",df["Rating"].sum()); print("Mean:",df["Rating"].mean()); print("Std:",df["Rating"].std())
