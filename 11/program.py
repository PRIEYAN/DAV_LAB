# DAV Lab – Program 11
# Source: CS4503 Data Analytics and Visualization Lab Manual
# Z-Test

from pathlib import Path
import pandas as pd
DATA=Path(__file__).resolve().parents[1]/'data'
uci=pd.read_csv(DATA/'uci_diabetes.csv'); pima=pd.read_csv(DATA/'pima_diabetes.csv')
from statsmodels.stats.weightstats import ztest
z,p=ztest(uci['Glucose'],value=100); print(f'Z-Statistic: {z:.4f}'); print(f'P-Value: {p:.4f}'); print('Reject H0' if p<.05 else 'Fail to reject H0')
