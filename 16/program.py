# DAV Lab – Program 16
# Source: CS4503 Data Analytics and Visualization Lab Manual
# Time Series Analysis

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.arima.model import ARIMA
data=pd.read_csv(Path(__file__).resolve().parents[1]/'data'/'diabetes9.csv')
plt.figure(figsize=(12,5)); plt.plot(data['Glucose']); plt.title('Time Series of Glucose Levels'); plt.savefig('time_series.png'); plt.close()
decomp=seasonal_decompose(data['Glucose'],model='additive',period=30); fig=decomp.plot(); fig.set_size_inches(12,8); fig.savefig('decomposition.png'); plt.close(fig)
data['Glucose_MA']=data['Glucose'].rolling(7).mean(); plt.figure(figsize=(12,5)); plt.plot(data['Glucose'],label='Original'); plt.plot(data['Glucose_MA'],label='7-day Moving Average'); plt.legend(); plt.savefig('moving_average.png'); plt.close()
train_size=int(len(data)*.8); train,test=data['Glucose'][:train_size],data['Glucose'][train_size:]; model=ARIMA(train,order=(5,1,0)).fit(); forecast=model.forecast(steps=len(test)); print('Forecast first 10 values:',forecast.head(10).to_list()); plt.figure(figsize=(12,5)); plt.plot(test.index,test,label='Actual'); plt.plot(test.index,forecast,label='Forecast'); plt.legend(); plt.savefig('arima_forecast.png'); plt.close(); print('Time-series plots saved.')
