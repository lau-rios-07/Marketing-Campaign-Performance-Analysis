"""
Marketing Campaign Analysis

Data Cleaning Pipeline

Tasks:
- Remove constant columns
- Handle missing values
- Standardize marital status
- Create derived features
- Export clean dataset
- Load clean dataset into SQLite
"""




import pandas as pd
from pathlib import Path
import sqlite3




df = pd.read_csv("marketing_campaign.csv", sep="\t")


df.drop(
    columns=["Z_CostContact", "Z_Revenue"],
    inplace=True
)

df["Marital_Status"] = df["Marital_Status"].replace({
    "Alone": "Single"
})

df = df[
    ~df["Marital_Status"].isin(["YOLO", "Absurd"])
]


df["Income"] = df["Income"].fillna(df["Income"].median())

# Total historical spending
df["TotalSpent"] = (
    df["MntWines"]
    + df["MntFruits"]
    + df["MntMeatProducts"]
    + df["MntFishProducts"]
    + df["MntSweetProducts"]
    + df["MntGoldProds"]
)

CURRENT_YEAR = 2014

# Customer age at dataset reference year
df["Age"] = CURRENT_YEAR - df["Year_Birth"]


# Number of children and teenagers at home
df["Dependents"] = (
    df["Kidhome"]
    + df["Teenhome"]
)


df["Dt_Customer"] = pd.to_datetime(
    df["Dt_Customer"],
    format="%d-%m-%Y"
)


analysis_date = df["Dt_Customer"].max()


# Days since customer enrollment
df["CustomerTenureDays"] = (
    analysis_date - df["Dt_Customer"]
).dt.days



Path("data").mkdir(exist_ok=True)


df.to_csv(
    "data/marketing_campaign_clean.csv",
    index=False,
)



with sqlite3.connect(
    "marketing_campaign.db"
) as conn:

    df.to_sql(
        "customers",
        conn,
        if_exists="replace",
        index=False
    )







