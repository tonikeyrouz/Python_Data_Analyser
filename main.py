import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns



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
    


def visualize_data(df):
    text_cols = df.select_dtypes(exclude ="number").columns

    for col in text_cols:
        count = df[col].value_counts()

        if len(count) > 20:
            continue


    plt.figure()
    plt.bar(count.index, count.values)
    plt.title(f"Count of {col}")
    plt.xlabel(col)
    plt.ylabel("Count")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{col}_counts.png")
    plt.show()







df = load_data('pokemon_gen1.csv')

df = clean_data(df)

visualize_data(df)