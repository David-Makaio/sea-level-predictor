import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], alpha=0.5)

    # Create first line of best fit
    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_extended = list(range(df['Year'].min(), 2051))

    sea_level_extended = [slope * year + intercept for year in years_extended]
    plt.plot(years_extended, sea_level_extended, color='darkorange', label='Best Fit Line (1850-2050)')
    
    # Create second line of best fit
    df_recent = df[df['Year'] >= 2000]
    slope, intercept, r_value, p_value, std_err = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    
    years_extended = list(range(2000, 2051))
    sea_level_extended = [slope * year + intercept for year in years_extended]
    plt.plot(years_extended, sea_level_extended, color='darkblue', label='Best Fit Line (2000-2050)')

    # Add labels and title
    plt.title('Rise in Sea Level')
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.xlim(1850, 2075)
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()