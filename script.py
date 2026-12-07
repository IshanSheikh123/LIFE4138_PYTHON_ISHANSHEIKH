#!/usr/bin/env python

import pandas as pd # importing the necessary function libraries
import seaborn as sns
import matplotlib.pyplot as plt


INPUT_CSV = "pumpkins_01.csv" # the file containing the needed data. make sure file is in right area or it won't open, as I found out!
#OUTPUT_3_COUNTRIES = "3_countries.csv" needs to be called pumpkins_filtered
OUTPUT_3_COUNTRIES = "pumpkins_filtered.csv"
OUTPUT_BOXPLOT = "boxplot_3_countries.png"
OUTPUT_FACET = "FACETPLOT_PUMPKINS.png"
def load_data(filename):
    df = pd.read_csv(filename)
    #df["weight_lbs"] = pd.to.numeric(df["weight_lbs"], errors= coerce) # coerce turns string characters into NaN so data can be processed in later functions
    #df["weight_lbs"] = pd.to.numeric(df["weight_lbs"], errors= "coerce")
    df["weight_lbs"] = pd.to_numeric(df["weight_lbs"], errors= "coerce") # I realised later if weight_lbs needs this then estimated weight will also need this
    df = df.dropna(subset=["weight_lbs"])
    df["est_weight"] = pd.to_numeric(df["est_weight"], errors= "coerce")
   # df = df.dropna(subset=["est_weight"]) this would remove pumpkins which have data but don't have estimated weight which will affect my plots
    return df
# read brief and saw i need error handling. i found errors = coerce command on google and stackoverflow so added that in last.

df = load_data(INPUT_CSV)
#print(df.head()))
print(df.head())
print(df.dtypes)    # data loaded

def heaviest_pumpkin(df): # identify the heaviest pumpkin 
# life_expectancy[life_expectancy["Life_Expectancy"] == life_expectancy["Life_Expectancy"].max()] adapted this (from the questions worksheet)
    heaviest = df[df["weight_lbs"] == df["weight_lbs"].max()]
    return heaviest
heaviest = heaviest_pumpkin(df)
print(heaviest[["weight_lbs","id","variety", "city", "state_prov", "country"]])
# id contains year


def pounds_to_kilos(df): # allows conversion from lbs to kg 
    #diamonds["grams"] = diamonds["carat"] * 0.2   adapted this (from the questions worksheet)
    #1kg = 2.20462 lbs so need to divide by that much
    weight_kg = df["weight_kg"] = df["weight_lbs"] / 2.20462
    return weight_kg
pounds_to_kilos(df)
print(df["weight_kg"].head())
# pandas creates the new column.

def weight_class(df): # creating new column called weight class that wil allow weight to be catagorised
    # df = df.dropna(subset=["mass_mg"]) need dropna to remove na in weight otherwise can't catagorise. adapted this (from the questions worksheet)
    df = df.dropna(subset=["weight_kg"])
    #bins = [0, 33, 67, 100]
#labels = ['low', 'meduin', 'high']
#df['val1'] = pd.cut(df['val1'], bins, labels=labels)
#print(df) found pd.cut on stackoverflow. 
    bins = [0,250,500,10000] # need to specify lower and upper limit. world record is around 1400kg so 10000 should be enough.
    #labels = ['low', 'meduim', 'high']
    labels = ['light', 'medium', 'heavy']
   # df["weight_class" = pd.cut(df["weight_kg"], bins, labels=labels)
    df["weight_class"] = pd.cut(df["weight_kg"], bins, labels=labels)
    #print(df)
    return df
df = weight_class(df)
# plt.scatter(fish['Weight'], fish['Length1'], color='blue'). problem = only shows one colour
def plot_pumpkin_weights(df): # scatterplot of actual vs estimated weight
    plt.figure
    #sns.scatterplot(x="weight_lbs", y="est_weight", data=df, hue="weight_lbs") # found sns.scatterplot as sns.boxplot was from workshop so looked for this and found it. makes it simple
    sns.scatterplot(x="weight_lbs", y="est_weight", data=df, hue="weight_class") # need to colour based on weight_class. I forgot at first.
    plt.title("", fontsize=16) # if I remember correctly from the workshops they said it's prferred that there are no plot title
    plt.xlabel("actual_weight_lbs")
    plt.ylabel("estimated_weight_lbs")
    plt.tight_layout()
    plt.savefig("actual_vs_estimate_pumpkin.png") # found this on stackoverflow
    plt.show()
# using weight_lbs as est_weight is also in lbs so easier to compare.
plot_pumpkin_weights(df)
COUNTRIES_OF_CHOICE = ["Italy", "United States", "Japan"] 
def pick_3_countries(df): # I filtered 3 countries data out here.
 # df = df.loc[df["treatment"].isin(TREATMENTS)] from my translation as example 
    #df = df.loc[df["countries"].isin(
    #df = df.loc[df["country"].isin(COUNTRIES_OF_CHOICE)] DON'T NEED .LOC
    #df = df["country"].isin(COUNTRIES_OF_CHOICE0]
    #df = df[df["country"].isin[COUNTRIES_OF_CHOICE]]
    #df = df[df["country"].isin(COUNTRIES_OF_CHOICE)] # forgot to give this a name
    filtered_countries = df = df[df["country"].isin(COUNTRIES_OF_CHOICE)]
    filtered_countries.to_csv(OUTPUT_3_COUNTRIES, index = False)
    return filtered_countries
    #filtered_countries.to_csv(OUTPUT_3_COUNTRIES, index = False) This has to be above return 
# ong_data.to_csv(OUTPUT_LONG, index=False) from my translation # based on this made output_3countries at top of script
#pick_3_countries0df0
my_filtered_countries = pick_3_countries(df)

def highest_mean_pumpkin_weight(df): # of the 3 countries filtered I calculated  mean pumpkin weight and the highest mean pumpkin weight
# mean_age_by_sex = df.groupby('Sex')['Age'].mean() from workshop
   # mean_weight_3countries = df.groupby("country")["weight_lbs].mean()
    mean_weight_3countries = df.groupby("country")["weight_lbs"].mean()
#return mean_wemean_weight_3countries
    #return mean_weight_3countries
    mean_weight_3countries = mean_weight_3countries.sort_values() # sort.values from workshop with the fish
    #print("mean pumpkin weight by country:")
    print("mean pumpkin weight by country (smallest to largest):") # shows all 3 means smallest to largest # come back and find way to do just largest maybe.
    print(mean_weight_3countries) #found .index #now can pick out specific value
    #print(mean_weight_3countries.index[0]) gave lowest
    print("mean pumpkin weight by country. this is the highest:")
    print(mean_weight_3countries.index[2]) # this gives highest
    return mean_weight_3countries
#highest_mean_pumpkin_weight(filtered_countries)
# NameError: name 'filtered_countries' is not defined. didn't define the previous function so it wasn't passed through.
highest_mean_pumpkin_weight(my_filtered_countries)
# find way to display only the highest maen from the new outputs
#

def variety_mean_weight_pumpkins(df): #gets the mean weight of each variety of pumpkin from the countries chosen
   # mean_weight_variety = df.groupby("country")("variety")["weight_lbs"].mean()
    # looked at my r to python trasnlation to help here specifically for mixing country and variety
    mean_weight_variety = df.groupby(["country", "variety"])["weight_lbs"].mean()
    # then its same as the previous function
    mean_weight_variety = mean_weight_variety.sort_values()
    print("mean pumpkin weight by country and variety (smallest to largest):") # found way to do it specifically
    print(mean_weight_variety)
    print("lowest mean weight country and variety:") 
    print(mean_weight_variety.index[0]) 
    return mean_weight_variety

variety_mean_weight_pumpkins(my_filtered_countries)

# found way from workshop and google to display the specific thing I need. .index so went  back and added it to both functions to answer question 7 entirely and specifically.

#plt.figure(figsize=(10, 6))
#sns.boxplot(x='Species', y='Length1', data=fish, hue='Species', palette='colorblind', legend=False)
#plt.title('Fish Length by Species', fontsize=16)
#plt.xlabel('Species')
#plt.ylabel('Fish Length (cm)')
#plt.tight_layout()
#plt.show() the template im using is from the workshop


def boxplot_3_countries(df): # creating boxplot from 3 chosen countries
    plt.figure(figsize=(10, 6))
   #sns.boxplot(x='country', y='weight_kg', data='countries', hue='countries', palette='colorblind', legend=False)
    #sns.boxplot(x="country", y="weight_kg", data="df", hue="countries", palette='colorblind', legend=False) df doesnt need "" also countries is wrong for hue
    sns.boxplot(x="country", y="weight_kg", data=df, hue="country", palette='colorblind', legend=False) 
    plt.title("", fontsize=16) # I think I remember mention that we shouldn't title our plots/
    plt.xlabel("country")
    plt.ylabel('weight_kg') # how the plot will look
    plt.tight_layout() 
    #plt.show() saved blank image when first
    plt.savefig(OUTPUT_BOXPLOT) # found this on google
    plt.show()
    # needed to make another output png for this at top

boxplot_3_countries(my_filtered_countries)

# need to make facetplot now
# g=sns.FacetGrid(data=sub_category_profit, col="sub_category", col_wrap=4)
#g.map_dataframe(sns.barplot, x="region", y="profit") example I found from stackoverflow that I will adapt
# actually I realised this is facetgrid not plot
# looked at seaborn website and youtube to find out how to do this. found sns.catplot
def facetplot(df): # creating facetplot
    #facet = sns.catplot(x = "country", y = "weight_kg", data=df, kind = "box", col = "variety"
    #facet = sns.catplot(x = "country", y = "weight_kg", data=df, kind = "box", col = "variety") # this worked but I seen the image was too hard to output on report document so googled way to make it easier to transfer found colwrap
    facet = sns.catplot(x = "country", y = "weight_kg", data=df, kind = "box", col = "variety", col_wrap=4)
    #facet.set.axis.label("country","weight_kg")
    #facet.set_axis_label("country","weight_kg")
    facet.set_axis_labels("country","weight_kg")
    #plt.show() saved blank image when first
    plt.savefig(OUTPUT_FACET)
    plt.show() 

facetplot(my_filtered_countries)

