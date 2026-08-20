# DAV Lab – Program 7
# Source: CS4503 Data Analytics and Visualization Lab Manual
# Bivariate Linear and Logistic Regression

from pathlib import Path
import pandas as pd
DATA=Path(__file__).resolve().parents[1]/'data'
uci=pd.read_csv(DATA/'uci_diabetes.csv'); pima=pd.read_csv(DATA/'pima_diabetes.csv')
from sklearn.linear_model import LinearRegression,LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score,accuracy_score
import matplotlib.pyplot as plt
def linear(df):
    X=df[['Glucose']]; y=df['BMI']; m=LinearRegression().fit(X,y); pred=m.predict(X); print('Linear R2:',r2_score(y,pred))
    plt.scatter(X,y); plt.plot(X,pred); plt.xlabel('Glucose'); plt.ylabel('BMI'); plt.savefig('linear_regression.png'); plt.close()
def logistic(df):
    X=df[['Glucose','BloodPressure','BMI','Age']]; y=df['Outcome']; a,b,c,d=train_test_split(X,y,test_size=.2,random_state=42,stratify=y); m=LogisticRegression(max_iter=1000).fit(a,c); print('Logistic Accuracy:',accuracy_score(d,m.predict(b)))
linear(uci); linear(pima); logistic(uci); logistic(pima)
