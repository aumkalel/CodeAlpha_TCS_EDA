import pandas as pd

df=pd.read_csv('tcs_stock.csv')

print(df.head(15))

print(df.info())

print(df.describe())

print(df.isnull().sum())

print(df.shape)

print(df.duplicated().sum())

print(df["Open"].max())
print(df["Open"].min())

print(df["close"].max())
print(df["close"].min())

print(df["volume"].max())
print(df["volume"].mean())

print(df.corr(numeric_only=True))

print(df["Date"]==pd.to_datetime(df["Date"]))

Q1 = df["close"].quantile(0.25)
Q3 = df["close"].quantile(0.75)
IQR = Q3 - Q1

outliers = df[
    (df["close"] < Q1 - 1.5*IQR) |
    (df["close"] > Q3 + 1.5*IQR)
]

print("Outliers:", len(outliers))