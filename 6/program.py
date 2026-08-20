from pathlib import Path
import pandas as pd
import numpy as np
from scipy.stats import skew,kurtosis
DATA=Path(__file__).resolve().parents[1]/"data"
uci=pd.read_csv(DATA/"uci_diabetes.csv"); pima=pd.read_csv(DATA/"pima_diabetes.csv")
cols=["Glucose","BloodPressure","SkinThickness","Insulin","BMI","DiabetesPedigreeFunction","Age"]
def analyze(df):
    return pd.DataFrame({c:{"Mean":df[c].mean(),"Median":df[c].median(),"Mode":df[c].mode().iloc[0],"Variance":df[c].var(),"Standard Deviation":df[c].std(),"Skewness":skew(df[c]),"Kurtosis":kurtosis(df[c])} for c in cols}).T
print("UCI Diabetes:",analyze(uci)); print("Pima Indians Diabetes:",analyze(pima))
