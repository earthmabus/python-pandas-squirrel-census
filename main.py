import pandas


df_squirrels = pandas.read_csv("./data/2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20250919.csv")

print(df_squirrels["Primary Fur Color"])

# Create a new DataFrame with the following information
# - Field 1, Fur Color (comes from the "Primary Fur Color" field from the original DataFrame; grey, cinnamon, black)
# - Field 2, Count


# get all the unique colors
s_furcolors = df_squirrels["Primary Fur Color"].unique()

# create a list of tuples for each color and count
color_population = []
for current_colorcolor in s_furcolors:
    if type(current_colorcolor) is str:
        df_squirrels_of_current_color = df_squirrels[df_squirrels["Primary Fur Color"] == current_colorcolor]
        current_color_size = len(df_squirrels_of_current_color)
        color_population.append( { "Fur Color" : current_colorcolor, "Size" : current_color_size } )

# created a list of tuples (i.e., a list of rows of items)
print(color_population)

# transform the list of tuples into a new DataFrame of the aformentioned structure
df_final = pandas.DataFrame.from_dict(color_population)
print(df_final)
df_final.to_csv("./data/color_counts.csv")
