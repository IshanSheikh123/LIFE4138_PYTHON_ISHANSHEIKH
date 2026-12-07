#!/usr/bin/env python3

"""
Description of code function: Generates a plot to display the effect of pesticide on growth of an object. 
It does this by comparing a control to the pesticide group. Then it saves the generated plot as a .png file

Suggested Improvements: maybe keep the group names ambiguous so different datasets can be ran or add in more error handling methods like checking if file exists in repository before loading it or check if it empty.

"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# imports the necessary tools


INPUT_CSV = "growth_data.csv" # the file containing the needed data
OUTPUT_PNG = "growth_plot.png" # the .png of the plot generated ie what it should be called

GROUP_ORDER = ["Control", "Pesticide"] # what order and what actually is required for plotting the later graphs

COLOURS = {
    "Control": "tab:blue",
    "Pesticide": "tab:orange"  # what colours each should be on plots
}

FIGURE_SIZE = (11, 7) # settings for the plot made later in the code.
DPI = 300 #dots per inch for the graph

SHOW_INDIVIDUALS = True # gives line to each individual when the condition is true in the later code
INDIVIDUAL_ALPHA = 0.15 # how the line should look when plotted. higher alpha = more visible

ERROR_BAR_CAPSIZE = 5  # error bar size for plot


def load_data(filename):
    df = pd.read_csv(filename)
    
    #required_columns = {
       # "group",
      #  "individual",
     #   "time",
       # "length"
    #}
    required_columns = {"group","individual","time","length"} # makes a set
    missing = required_columns - set(df.columns)


#missing = required_columns - set(df.columns) this won't work as they aren't the same data type. 
    missing = {"group","individual","time","length"} - set(df.columns)
    if missing:                             #indentation was wrong here. raise Valueerror + others t0 the correct indentation
        raise ValueError( f"Missing required columns: {missing}")
    df["time"] = pd.to_numeric(df["time"], errors="raise") # makes sure time is numeric
    df["length"] = pd.to_numeric(df["length"], errors="raise") # makes sure length is numeric

    df = df.sort_values(["group", "individual", "time"] )

    return df # now everything is under function correctly 



def calculate_summary(df): # create a single table to hold all these values.
    summary = (
        df.groupby(["group", "time"])
        .agg(
            mean=("length", "mean"), #mean=("growth", "median"),  no growth variable and it should be mean not median 
            sd=("length", "std"),
            n=("length", "count")
        )
        .reset_index()
    )
#summary 
#def summary(df): 
#summary(df):
    #summary(df)  this line was not needed at all. as we are still working within the same object/function
    summary["sem"] = summary["sd"] / np.sqrt(summary["n"]) #summary(np.sqrt["n"]) #summary["n"] needs to be square rooted for sem. this is a silent error
    return summary #needs to be right indentation level to be in the function


def plot_growth(df, summary):   # making figure using the summary table from the previous function
    fig, ax = plt.subplots(figsize=FIGURE_SIZE)

    for group in GROUP_ORDER:

        group_df = df[df["group"] == group] # only keeps current group

        group_summary = summary[           
            summary["group"] == group
        ].sort_values("time")             # sorts them by time after filtering

        if group_df.empty:
            print(f"Warning: No data for group '{group}'")
            continue   # error handling

        colour = COLOURS.get(group, "grey")  # chooses grey colour if the value does not meet correct conditions ie the colour dictionary


        if SHOW_INDIVIDUALS: # singluar line drawn for each individual using the alpha set at top 

            for individual, individual_df in group_df.groupby(
                "individual"
            ):

                ax.plot(
                    individual_df["time"],
                    individual_df["length"],
                    color=colour,                      # uses the TRUE statement from top to make the individual lines. alpha - 0.15
                    alpha=INDIVIDUAL_ALPHA,
                    linewidth=1
                )


        ax.errorbar(
            group_summary["time"],
            group_summary["mean"],
            #error=group_summary["sem"],
            yerr=group_summary["sem"], #yerr to get error bars not error
            fmt="o-",
            color=colour,
            linewidth=2.5,
            markersize=5,
            capsize=ERROR_BAR_CAPSIZE,
            capthick=1.5,                         # error bar to show sem on plot
            elinewidth=1.5,
            label=f"{group} (mean ± SEM)",
            zorder=10
        )

# labelling the key points on graph
    ax.set_title(
        "Growth: Control vs Pesticide",
        fontsize=16
    )

    ax.set_xlabel("Time (days)", fontsize=13)
    ax.set_ylabel("Length (mm)", fontsize=13)

    ax.grid(True, alpha=0.25)

    ax.legend(fontsize=12)

    plt.tight_layout()

    plt.savefig(
        OUTPUT_PNG,
        dpi=DPI,           # what the graph should be saved as
        bbox_inches="tight"
    )

    plt.show()


def main():  # making function to use all the previous functions so they can be run in one go.
    df = load_data(INPUT_CSV)

    print(f"Loaded {len(df)} measurements")

    print("\nGroups:")
    print(df["group"].value_counts())

    summary = calculate_summary(df)

    print("\nSummary statistics:")
    print(summary)

    plot_growth(df, summary)

    print(f"\nFigure saved to: {OUTPUT_PNG}")

main() # need to run the function 
