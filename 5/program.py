# DAV Lab – Program 5
# Source: CS4503 Data Analytics and Visualization Lab Manual
# Descriptive Analytics using Iris Dataset

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df=pd.read_csv('../data/iris_dataset.csv'); print(df.info()); print(df.describe()); print(df['species'].value_counts())
df.hist(figsize=(8,6),edgecolor='black'); plt.suptitle('Feature Distributions'); plt.tight_layout(); plt.savefig('iris_histograms.png'); plt.close()
sns.boxplot(data=df,x='species',y='sepal length (cm)'); plt.title('Sepal Length Comparison'); plt.savefig('iris_boxplot.png'); plt.close()
sns.pairplot(df,hue='species'); plt.savefig('iris_pairplot.png'); plt.close(); print('Plots saved.')
