import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data = pd.read_csv("pollution_data.csv")

X = data[['pm25','pm10','no2','co','so2']]
y = data['health_risk']

model = RandomForestClassifier()
model.fit(X,y)

pickle.dump(model, open("model.pkl","wb"))

print("Model trained and saved!")