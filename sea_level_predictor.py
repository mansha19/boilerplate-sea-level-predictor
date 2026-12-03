import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    df= pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.figure(figsize=(12,6))
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Create first line of best fit
    res_all = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years_all = pd.Series(range(df["Year"].min(), 2051))
    plt.plot(years_all, res_all.intercept + res_all.slope * years_all, "r")

    # Create second line of best fit
    df_recent = df[df["Year"] >=2000]
    res_recent = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])
    Years_recent= pd.Series(range(2000, 2051))
    plt.plot(Years_recent, res_recent.intercept + res_recent.slope * Years_recent, "g")

    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()