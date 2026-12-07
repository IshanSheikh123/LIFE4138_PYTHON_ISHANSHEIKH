#!/usr/bin/env python
#!/usr/bin/env python3    
#shebang
import numpy as np
import pandas as pd
#import matplotlib.pyplot as plt # actually i probably dont need this 

#INPUT_CSV = "insect_growth.csv" 
#OUTPUT_PNG = "growth_plot.png" # just using these 2 as examples and then converting the r script to python language
INPUT_CSV = "insect_growth.csv"
OUTPUT_LONG = "insect_growth_long.csv"
OUTPUT_SUMMARY = "growth_summary.csv"
OUTPUT_GROWTH = "percentage_growth.csv"
OUTPUT_GROWTH_SUMMARY = "percentage_growth_summary.csv"
OUTPUT_WIDE = "growth_summary_wide.csv"
OUTPUT_TRANSPOSED = "growth_summary_transposed.csv" # these are all the files that needed to be created through this script.


#TREATMENTS = c("Low", "Moderate", "High")
#MEASUREMENT_DAYS = c(0, 7, 14, 21)
#TREATMENTS = c["Low", "Moderate", "High"]
#MEASUREMENT_DAYS = c[0, 7, 14, 21]

TREATMENTS = ["Low", "Moderate", "High"]
MEASUREMENT_DAYS = [0, 7, 14, 21]

#load_data <- function(filename) {
   # r version 
  #df <- read.csv(filename)

 # required_columns <- c(
   # "individual",
  #  "treatment",
  #  "mass_day0",
   # "mass_day7",
  #  "mass_day14",
   # "mass_day21"
#)
#def load_data(filename): python version example 
    #df = pd.read_csv("growth_data.csv") #needs filename here

    #required_columns = {"group","individual","time","length"} # a list of items needs to be written side by side.
    #missing = required_columns - set(df.columns)
    #missing = {"group","individual","time","length"} - set(df.columns)
   # if missing:                             #indentation was wrong here. raise Valueerror + others t0 the correct indentation
       # raise ValueError( f"Missing required columns: {missing}")
    #df["time"] = pd.to_numeric(df["time"], errors="raise")
   # df["length"] = pd.to_numeric(df["length"], errors="raise")

    #df = df.sort_values(["group", "individual", "time"] )

    #return df

#def Load_data(filename):
    #df = pd.read_csv("insect_growth.csv")
    #required_columns = {"individual", "treatment","mass_day0","mass_day7", "mass_day14","mass_day21"} #{"individual", "treatment","mass_day0","mass_day7", "mass_day14","mass_day21"]
    #missing = required - set(df.names) #set(df.columns)
    #missing = required -set(names(df))
 #if length(missing) < 0:
#stop(
 # print("Missing required columns:",
# print(missing, collapse = ", ")
# )
#def Load_data(filename):
   # df = pd.read_csv("insect_growth.csv") # remember to make it generalised later!!!!!
   # required_columns = {"individual", "treatment","mass_day0","mass_day7", "mass_day14","mass_day21"}
    #missing = required - set(df.columns)
    #missing - set(required) - set(df.columns)     
   # missing = set(required) - set(df.columns)            
   # if len(missing) > 0:                                                        
      #   raise ValueError( f"Missing required columns: [missing]")                    
   # if df("individual") = duplicate                                                     
       # raise ValueError( f"Duplicate individual identifiers found")                        

#df.select_dtypes(include=['int64','float64']) # choosing int & float from stackoverflow                                                                                           #)
#df.duplicated(subset=['Student']).any() example code from stackoverflow
def Load_data(filename):
    #df = pd.read_csv("insect_growth.csv") # remember to make it generalised later!!!!!
    df = pd.read_csv(filename) 
    required_columns = {"individual", "treatment","mass_day0","mass_day7", "mass_day14","mass_day21"}
    #missing = required - set(df.columns)
    #missing - set(required) - set(df.columns)     
    #missing = set(required) - set(df.columns)
    missing = set(required_columns) - set(df.columns) 
    #if len(missing) > 0:     
    #if len(missing) < 0:
    if len(missing) > 0:
         #raise ValueError( f"Missing required columns: [missing]")                  
        raise ValueError( f"Missing required columns: {missing}") 
    if df.duplicated(subset=["individual"]).any():                            #if df("individual") = duplicate                                                      
        raise ValueError( f"Duplicate individual identifiers found")   
    #mass_columns = {"mass_day0","mass_day7","mass_day14","mass_day21"}
    mass_columns = ["mass_day0","mass_day7","mass_day14","mass_day21"]
    #if df.select_dtypes(!include=['int64','float64']):
        #raise ValueError( f"Body mass columns must contain numeric values")
    #if df(mass_columns).select_dtypes(!include=['int64','float64']):
        #raise ValueError( f"Body mass columns must contain numeric values")
    #if df(mass_columns).select_dtypes(not(include=['int64','float64'])):
        #raise ValueError( f"Body mass columns must contain numeric values") # need to add not which i found in google. not = !
 #if df(mass_columns).select_dtypes(not(include=['int64','float64'])):
        #raise ValueError( f"Body mass columns must contain numeric values")
    #help(pd.DataFrame.select_dtypes) I used this to find exclude. I found this command on google.
    #if df[mass_columns].select_dtypes(exclude="number").empty: # need to add not 
    #if df[mass_columns].select_dtypes(not(exclude="number")).empty:
     #if not df[mass_columns].select_dtypes(not(exclude="number")).empty:
    #if not df[mass_columns].select_dtypes(exclude="number")).empty
    if not df[mass_columns].select_dtypes(exclude="number").empty:
        raise ValueError( f"Body mass columns must contain numeric values")
        #return (df)
    return df
df = Load_data("insect_growth.csv")
#print(df(head))
#print(df.head)() wrong bracket use
#print(df.head()) # using this to check it worked

def reshape_data(df):
#pd.melt(df, id_vars='date', value_vars=['AA', 'BB', 'CC'])  found pd.melt on stackoverflow
#pd.melt(df, id_vars='individual', 'treatment', value_vars=['mass_day0', 'mass_day7', 'mass_day14', 'mass_day21'])
#pd.melt(df, id_vars=['individual', 'treatment'], value_vars=['mass_day0', 'mass_day7', 'mass_day14', 'mass_day21'])
#pd.melt(df, "day"=['individual', 'treatment'], "mass_mg"=['mass_day0', 'mass_day7', 'mass_day14', 'mass_day21'])
#pd.melt(df, id_vars=['individual', 'treatment'], value_vars=['mass_day0', 'mass_day7', 'mass_day14', 'mass_day21']) # data can't call on day and mass_mg later as they are not the column name.
#pd.melt(df, id_vars=['individual', 'treatment'], value_vars=['mass_day0', 'mass_day7', 'mass_day14', 'mass_day21'],var_name="day", value_name="mass_mg") # forgot to name it long_data so it crashed as it couldn't call on it later.
    long_data = pd.melt(df, id_vars=['individual', 'treatment'], value_vars=['mass_day0', 'mass_day7', 'mass_day14', 'mass_day21'], var_name="day", value_name="mass_mg")
#  long_data$day <- as.numeric(
    #sub("mass_day", "", long_data$day)
  #) the r version here just to help
# come back here 
#my_input = int(my_input) example from stackoverflow
#int(long_data(day))
    #int(long_data["day"])
#long_data(df)
#long_data = reshape_data(df) gave this TypeError: int() argument must be a string, a bytes-like object or a real number, not 'Series'
# pd.to_numeric(s) from stackoverflow. this converts the strings into numerics
    #long_data("day") = pd.to_numeric(long_data("day")) needs square brackets
    long_data["day"] = long_data["day"].str.replace("mass_day", "")
    long_data["day"] = pd.to_numeric(long_data["day"])
    return long_data
#long_data = reshape_data(df) checking if function worked
# df['range'] = df['range'].str.replace found on stackoverflow needed to get rid of day like in the r script.
#long_data["day"] = long_data["day"].str.replace(, "")
    #long_data$day <- as.numeric(
   # sub("mass_day", "", long_data$day) the r script version 
#long_data["day"] = long_data["day"].str.replace("mass_day", "")

def clean_data(df):
    # df.loc[df['column_name'] == some_value] filter eqivalent in python from stackoverflow.
    #df.loc[df["treatment"] == "TREATMENTS"] 
    # In [14]: s.isin([2, 4]) found this on stackoverflow so isin is eqivalent function to %in% in r
        df = df.loc[df["treatment"].isin(TREATMENTS)]
        df = df.loc[df["day"].isin(MEASUREMENT_DAYS)]
        #df = df.loc[df[!"mass_mg"] == na()]
        #df = df.loc[df[exclude="mass_mg"] == na()]
    # df.dropna(subset=[1]) found this on stackoverflow. subset lets you choose specific column
        df = df.dropna(subset=["mass_mg"])
        df = df.loc[df["mass_mg"] > 0] 
        df = df.sort_values(["treatment", "individual", "day"])
       # return clean_data
        return df
def calculate_summary(df): # the same as the plot growth script just adapted
    summary = (
        df.groupby(["treatment", "day"])
        .agg(
            mean_mass=("mass_mg", "mean"),  
            sd_mass=("mass_mg", "std"),  # sd=("mass_mg", "sd"),
            n=("mass_mg", "count")
        )
        .reset_index()
    )
   #summary["sem"] = summary["sd"] / np.sqrt(summary["n"]) 
    summary["sem"] = summary["sd_mass"] / np.sqrt(summary["n"])
    return summary 

def calculate_growth(df):
   # df = df.loc[df["day"] > (0, 21)) actually it has to be in not compared to. and wrong brackets. only need day 0 and 21 to calc overall growth
    #df.loc[df["day"].isin([0, 21])] 
    growth_data = df.loc[df["day"].isin([0, 21])]
    # df.pivot(index='patient', columns='obs', values='score') this makes wide data. found on stackoverflow
    #df.pivot(index=["individual", "treatment"], columns="day", values="mass_mg")
    #growth_data.pivot(index=["individual", "treatment"], columns="day", values="mass_mg") need to make it new growth_data
    growth_data = growth_data.pivot(index=["individual", "treatment"], columns="day", values="mass_mg")
    # df = df.dropna(subset=["mass_mg"]) need to adapt this
    growth_data = growth_data.dropna(subset=[0,21]) # remove data that doesnt have measurement for day 0 or 21
    #growth_data["percentage_growth"] = ((growth_data[21] - growth_data[0]) / growth_data["0"] * 100) #googled adding column
    growth_data["percentage_growth"] = ((growth_data[21] - growth_data[0]) / growth_data[0] * 100)
    #df = df.sort_values(["treatment", "individual", "day"]) adapt this
    #df = d
    growth_data = growth_data.sort_values(["treatment", "individual"])
    return growth_data

def summarise_growth(df):
    summary = (
        df.groupby("treatment")
        .agg(
            mean_growth=("percentage_growth", "mean"),          #mean_growth= mean("percentage_growth"),  
            sd_growth=("percentage_growth", "std"),  
            n=("percentage_growth", "count")                               #n=("mass_mg", "count")
        )
        .reset_index()
    )
   #summary["sem"] = summary["sd"] / np.sqrt(summary["n"])  
    summary["sem"] = summary["sd_growth"] / np.sqrt(summary["n"])
    return summary 
# mostly just adapting the earlier calculate_summary function

def reshape_summary(summary):
    #mean_data = summary(["treatment", "day", "mean_mass"])
    mean_data = summary[["treatment", "day", "mean_mass"]]
     #df.pivot(index=["individual", "treatment"], columns="day", values="mass_mg") just here to look at example
    #df.pivot(index=["treatment"], columns="
    #df.pivot(index=["day"], columns="treatment", values ="mass_mg")
    #mean_data.pivot(index=["day"], columns="treatment", values ="mass_mg")
    wide_summary = mean_data.pivot(index=["day"], columns="treatment", values ="mean_mass")
    #wide_summary.sort_values("day") not working? 
    # (index=["day"] day is index now I think thats why
    # found sort_index command on stackoverflow
    wide_summary.sort_index()
    #transposed = 
    #(insert command).to_numpy() to make a df into a matrix. from stackoverflow
    #wide_summary["TREATMENTS"].to_numpy()
    #wide_summary[TREATMENTS].to_numpy()
    #transposed
   # df.set_index('Attribute',inplace=True)
#df.transpose() transpose command in pandas from stackoverflow
    #df.transpose(wide_summary[TREATMENTS].to_numpy())
    #wide_summary.transpose(wide_summary[TREATMENTS].to_numpy())
    # found .transpose() stackoverflow and google. it doesnt need a matrix beforehand
    #transposed = wide_summary[TREATMENTS].transpose() this was working but made it longer than necessary
    # transposed <- as.data.frame(transposed) r version. not needed as already df
    #  names(transposed) <- paste0(
    #"day",
    #wide_summary$day these are the r version
    #add_prefix from google
   # transposed("day") = 
  # COME BACK HERE!!!
    #transposed.day
    #transposed.columns("day")
    # .astype(str) from google
    transposed = mean_data.pivot(index="treatment", columns="day", values="mean_mass").add_prefix("day").reset_index()
    #return df
    #return 
    #return wide_summary, transposed these are dictionaries 
    #return {"wide": wide_summary}
    #return {"transposed": transposed} can't call 1 at a time
    return {"wide": wide_summary, "transposed": transposed}

def export_results(long_data,summary,growth_data,growth_summary,reshaped):
    # df.to_csv is csv maker eqivalent in python. from stackoverflow
    long_data.to_csv(OUTPUT_LONG, index=False)
    summary.to_csv(OUTPUT_SUMMARY, index=False)
    growth_data.to_csv(OUTPUT_GROWTH, index=False)
    #growth_summary.to.csv(OUTPUT_GROWTH_SUMMARY, index=False)
    growth_summary.to_csv(OUTPUT_GROWTH_SUMMARY, index=False)
    reshaped["wide"].to_csv(OUTPUT_WIDE, index=False)
    reshaped["transposed"].to_csv(OUTPUT_TRANSPOSED, index=False)
    print("All results exported successfully")
# now need to call on all functions
df = Load_data(INPUT_CSV)
long_data = reshape_data(df)
long_data = clean_data(long_data)
summary = calculate_summary(long_data)
growth_data = calculate_growth(long_data)
growth_summary = summarise_growth(growth_data)
reshaped = reshape_summary(summary)
print("\nBody mass summary:")
print(summary)
print("\nPercentage growth summary:")
print(growth_summary)
export_results(long_data, summary, growth_data, growth_summary, reshaped)
#--> 245     growth_summary.to.csv(OUTPUT_GROWTH_SUMMARY, index=False)
#    246     reshaped["wide"].to_csv(OUTPUT_WIDE, index=False)
#    247     reshaped["transposed"].to_csv(OUTPUT_TRANSPOSED, index=False)
#    248     print("All results exported successfully")

#File ~/miniconda3/envs/lectures/lib/python3.12/site-packages/pandas/core/generic.py:6434, in NDFrame.__getattr__(self, name)
  # 6430             and name not in self._accessors
 #  6431             and self._info_axis._can_hold_identifiers_and_holds_name(name)
  # 6432         ):
 # 6433             return self[name]
#-> 6434         return object.__getattribute__(self, name)
# error due to csv not being made?


# In[ ]:




