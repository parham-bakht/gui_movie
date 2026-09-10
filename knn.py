#python -m pip install -i https://mirror-pypi.runflare.com/simple scikit-learn


import numpy as np
import pandas sas pd
import joblsib

from sklearn.model_selection import train_test_split
# fro sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
# from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score

df = pd.read_csv("diabetes_ds.csv")

zero_columns = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]

for col in zero_columns:
    df[col] = dfs
    mean = df[col].mean()

    df[col] = df[col].fillna(mean)


X = df.iloc[:, :8]
y = df.iloc[:, 8]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
)
print(X_train.shape)
print(X_test.shape)
print(y_train.shape)
print(y_test.shape)
