import pandas
from collections import Counter
# import csv

# with open("weather-data.csv") as file:
#     data = csv.reader(file)
#     for item in data:
#         if item[2] != "condition":
#             print(item[2])

# data2 = pandas.read_csv("weather-data.csv")
# print(data2.__len__())

#dataframe, series

# data = pandas.read_csv("weather-data.csv")
# # print series
# day = data["day"]
# temperature = data["temp"]
# #another way to print series
# data_condition = data.condition
# #method of series
# max_temp = temperature.max()
# sum_temp = temperature.sum()
# #to list from series
# print(len(temperature.to_list()))
# #getting rows

# mon_data = data[data.day == "Monday"]
# print(mon_data.temp[0])
# #dataframe to dictionary
# data_dict = data.to_dict()

# student = {"name":["raju","kaju","siba"],"marks":[45,28,76]}
# new_data = pandas.DataFrame(student)
# new_data.to_csv("new_data.csv")

# print(new_data)


data = pandas.read_csv("squirrel-data.csv")

color_list = data["Primary Fur Color"].to_list()

g_count = len(data[data["Primary Fur Color"] == "Gray"])
c_count = len(data[data["Primary Fur Color"] == "Cinnamon"])
b_count = len(data[data["Primary Fur Color"] == "Black"])


color_count_dict = {"color":["Gray","Cinnamon","Black"],"count":[g_count,c_count,b_count]}
new_data = pandas.DataFrame(color_count_dict)
new_data.to_csv("color_count1.csv")
print(g_count)