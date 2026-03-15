import pandas as pd

# data = pd.read_csv("PYTHON - PROJECTS/WeatherData-CSV/weather_data.csv")
# print (type(data))
# # print (data["temp"][0])
# # print(data.to_dict()["temp"])
# # print (data.to_json())


# ## Data Frame and Series (Columns)
# print (data["temp"].mean())
# print (data.temp.max())


# ## Row Retreival
# print ("TEMP Retrieval")
# print (data[data.day == "Monday"].temp)
# print (data[data.temp > 15])
# print (data.head(3))

# df = pd.read_csv("PYTHON - PROJECTS/WeatherData-CSV/2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
# #print (df.columns)

# #print(df["Primary Fur Color"].unique())
# data = df["Primary Fur Color"].value_counts()
# print(data.to_dict())

# print("\nCSV File\n")
# data.to_csv("squirrel_data.csv")

# sq_df = pd.read_csv("squirrel_data.csv")
# print(sq_df)