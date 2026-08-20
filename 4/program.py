import pandas as pd
text_df=pd.read_csv("../data/Google_data.csv"); excel_df=pd.read_excel("../data/data.xlsx"); web_df=pd.read_csv("../data/countries.csv")
print("CSV:",text_df.head()); print("Excel:",excel_df.head()); print("Web-style CSV:",web_df.head())
text_df=text_df.ffill(); excel_df=excel_df.bfill(); web_df=web_df.dropna()
text_df.to_csv("processed_text.csv",index=False); excel_df.to_excel("processed_excel.xlsx",index=False); print("Processed files saved.")
