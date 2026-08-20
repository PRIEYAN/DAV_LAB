# DAV Lab – Program 13
# Source: CS4503 Data Analytics and Visualization Lab Manual
# One-Way ANOVA

from pathlib import Path
import pandas as pd
DATA=Path(__file__).resolve().parents[1]/'data'
uci=pd.read_csv(DATA/'uci_diabetes.csv'); pima=pd.read_csv(DATA/'pima_diabetes.csv')
from scipy.stats import f_oneway
for col in ['Glucose','BloodPressure','BMI']:
 f,p=f_oneway(uci[col],pima[col]); print(f'{col}: F={f:.4f}, p={p:.4f}')
