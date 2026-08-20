# DAV Lab – Program 9
# Source: CS4503 Data Analytics and Visualization Lab Manual
# Comparison of UCI and Pima Results

from pathlib import Path
import pandas as pd
DATA=Path(__file__).resolve().parents[1]/'data'
uci=pd.read_csv(DATA/'uci_diabetes.csv'); pima=pd.read_csv(DATA/'pima_diabetes.csv')
from scipy.stats import skew,kurtosis
cols=['Glucose','BloodPressure','BMI']
for name,df in [('UCI',uci),('Pima',pima)]:
 print(name); print(df[cols].agg(['mean','median','var','std']))
 print('Skewness:',df[cols].apply(skew).to_dict()); print('Kurtosis:',df[cols].apply(kurtosis).to_dict())
print('Comparison complete. R2/accuracy should be computed from Programs 7 and 8 rather than hard-coded.')
