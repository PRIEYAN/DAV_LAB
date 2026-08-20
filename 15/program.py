# DAV Lab – Program 15
# Source: CS4503 Data Analytics and Visualization Lab Manual
# Building and Validating Logistic Models

from pathlib import Path
import pandas as pd
DATA=Path(__file__).resolve().parents[1]/'data'
uci=pd.read_csv(DATA/'uci_diabetes.csv'); pima=pd.read_csv(DATA/'pima_diabetes.csv')
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
features=['Glucose','BloodPressure','BMI']
fig,axes=plt.subplots(1,2,figsize=(10,4))
for ax,(name,df) in zip(axes,[('UCI',uci),('Pima',pima)]):
 Xtr,Xte,ytr,yte=train_test_split(df[features],df['Outcome'],test_size=.2,random_state=42,stratify=df['Outcome']); m=LogisticRegression(max_iter=1000).fit(Xtr,ytr); pred=m.predict(Xte); print(name,f'Accuracy={accuracy_score(yte,pred):.4f}, Precision={precision_score(yte,pred,zero_division=0):.4f}, Recall={recall_score(yte,pred,zero_division=0):.4f}, F1={f1_score(yte,pred,zero_division=0):.4f}'); sns.heatmap(confusion_matrix(yte,pred),annot=True,fmt='d',ax=ax); ax.set_title(name)
plt.tight_layout(); plt.savefig('confusion_matrices.png'); plt.close()
