import pandas as pd
import numpy as np
file = "pandas_data_cleaning_practice.csv"
df=pd.read_csv(file)
print(df.columns)
print()
# DATA INSPECTION ==========
# print(df.head())
# print(df.tail())
# print(df.shape)
# print(df.info())
# print(df.describe())
# MISSING VALUES CLEANING============
# print(df.isnull())
# print(df.isna().sum())
# print(df.isna().mean()*100)
# df['Rating']=df['Rating'].fillna(0)
# df['City']=df['City'].fillna('Unknown')
# df.dropna(subset=['Customer_Name'],inplace=True)
# df['Email']=df['Email'].fillna('Unknown')
# DUPLICATE DATA CLEANING===========================
# print(df.duplicated())
# print(df.duplicated().sum())
# print(df[df.duplicated(keep=False)])
# df.drop_duplicates(inplace=True)
# df.drop_duplicates(subset=['Order_ID'],keep='first',inplace=True)
#

# EXTRA SPACES AND TEXT CLEANING==============================
# df['Customer_Name']=(df['Customer_Name'].str.strip().str.title())
# df['Email']=df['Email'].str.strip().str.lower()
# df['City']=df['City'].str.strip().str.title()
# df['Category']=df['Category'].str.strip().str.title()
# df['Payment_Status']=df['Payment_Status'].str.strip().str.title()

# DATA TYPE CHANGE======================

df["Quantity"]=df["Quantity"].replace('five',5)
# print(df.dtypes)