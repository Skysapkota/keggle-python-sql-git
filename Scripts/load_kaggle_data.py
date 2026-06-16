import pandas as pd 
df = pd.read_csv(r"C:\Users\user\Downloads\Aakash.csv\SuperMarket Analysis.csv.csv")
print(df.head())
print(df.shape)
print(df.columns)

print(df.isnull().sum())
print(df.duplicated().sum())

from sqlalchemy import create_engine 
engine = create_engine("postgresql+psycopg2://postgres:Aakash@localhost:5432/kaggledb")

df.to_sql("kaggle_data", engine, if_exists="replace", index=False)
print("Data loaded successfully")