from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
uci=pd.read_csv(Path(__file__).resolve().parents[1]/"data"/"uci_diabetes.csv")
fig,axes=plt.subplots(1,2,figsize=(12,5))
for ax,col in zip(axes,["Glucose","BMI"]):
    ax.hist(uci[col],density=True,bins=20,alpha=.6); x=np.linspace(uci[col].min(),uci[col].max(),200); ax.plot(x,norm.pdf(x,uci[col].mean(),uci[col].std())); ax.set_title(f"Normal Curve - {col}")
plt.tight_layout(); plt.savefig("normal_curves.png"); plt.close(); print("normal_curves.png saved")
