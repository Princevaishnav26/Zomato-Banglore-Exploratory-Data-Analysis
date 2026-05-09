import numpy as np
import pandas as pd

file_name = "zomato.csv"

def load_data():
    df = pd.read_csv(file_name)
    return df

def column_drop(df):
    df = df.drop(["url", "address", "phone","dish_liked", "menu_item"], axis=1)
    return df

def clean_rate(df):
    df["rate"] = df["rate"].replace("NEW", np.nan)
    df["rate"] = df["rate"].replace("-", np.nan)
    df["rate"] = df["rate"].str.replace("/5", "")
    df["rate"] = df["rate"].str.strip()
    df = df.dropna(subset=["rate"])
    df["rate"] = df["rate"].astype(float)
    return df

def clean_approx_cost(df):
    df["approx_cost(for two people)"] = df["approx_cost(for two people)"].str.replace(",", "")
    df = df.dropna(subset=["approx_cost(for two people)"])
    df["approx_cost(for two people)"] = df["approx_cost(for two people)"].astype(float)    
    return df

def clean_rest_type(df):
    df = df.dropna(subset=["rest_type"])
    return df

def clean_location(df):
    df = df.dropna(subset=["location"])
    return df

def clean_cuisines(df):
    df = df.dropna(subset=["cuisines"])
    return df

def get_top_locations(df):
    locations = df["location"].value_counts()
    locations = locations.head(10)
    location_names = locations.index
    restaurant_count = locations.values
    return location_names, restaurant_count

def online_order_vs_rate(df):
    mean_rate = df.groupby("online_order")["rate"].mean()
    return mean_rate


