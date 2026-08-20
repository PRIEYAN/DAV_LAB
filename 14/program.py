# DAV Lab – Program 14
# Source: CS4503 Data Analytics and Visualization Lab Manual
# Building and Validating Linear Models

from pathlib import Path
import pandas as pd
DATA=Path(__file__).resolve().parents[1]/'data'
uci=pd.read_csv(DATA/'uci_diabetes.csv'); pima=pd.read_csv(DATA/'pima_diabetes.csv')
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score,mean_squared_error,mean_absolute_error
import matplotlib.pyplot as plt
features=['Glucose','BloodPressure','BMI']; target='Age'
for name,df in [('UCI',uci),('Pima',pima)]:
 Xtr,Xte,ytr,yte=train_test_split(df[features],df[target],test_size=.2,random_state=42); m=LinearRegression().fit(Xtr,ytr); pred=m.predict(Xte); print(name, f'R2={r2_score(yte,pred):.4f}, MSE={mean_squared_error(yte,pred):.4f}, MAE={mean_absolute_error(yte,pred):.4f}')
