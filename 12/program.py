# DAV Lab – Program 12
# Source: CS4503 Data Analytics and Visualization Lab Manual
# Independent T-Test

from pathlib import Path
import pandas as pd
DATA=Path(__file__).resolve().parents[1]/'data'
uci=pd.read_csv(DATA/'uci_diabetes.csv'); pima=pd.read_csv(DATA/'pima_diabetes.csv')
from scipy.stats import ttest_ind
for col in ['Glucose','BloodPressure','BMI']:
 t,p=ttest_ind(uci[col],pima[col],equal_var=False); print(f'{col}: t={t:.4f}, p={p:.4f}')
