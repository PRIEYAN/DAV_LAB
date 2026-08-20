# DAV Lab – Program 8
# Source: CS4503 Data Analytics and Visualization Lab Manual
# Multiple Regression

from pathlib import Path
import pandas as pd
DATA=Path(__file__).resolve().parents[1]/'data'
uci=pd.read_csv(DATA/'uci_diabetes.csv'); pima=pd.read_csv(DATA/'pima_diabetes.csv')
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
features=['Glucose','BloodPressure','Age']
def run(df,name):
    Xtr,Xte,ytr,yte=train_test_split(df[features],df['BMI'],test_size=.2,random_state=42); m=LinearRegression().fit(Xtr,ytr); print(name,'R2:',round(r2_score(yte,m.predict(Xte)),4))
run(uci,'UCI'); run(pima,'Pima')
