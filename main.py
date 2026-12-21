import pandas as pd 
import numpy as np
import matplotlib as plt


def load_data(path):
    DataFrame = pd.read_csv(path)
    return DataFrame
    print("Data loaded")
    


def inspect_data(df):
    shape = df.shape
    print(df.info())
    print(f'Number of rows: {shape[0]}, Number of columns: {shape[1]}, {df.isna().sum().sum()} missing values.')



def clean_data(df):
    df_copy = df.copy()
    num_cols = df_copy.select_dtypes(include="number").columns
    text_cols = df_copy.select_dtypes(exclude="number").columns

    df_copy[num_cols] = df_copy[num_cols].fillna(df_copy[num_cols].median())
    df_copy[text_cols] = df_copy[text_cols].fillna("Unknown")
    print("DataFrame cleaned.")
    return df_copy
    






df = load_data('pokemon_gen1.csv')
inspect_data(df)

print(clean_data(df).head())

    