import pandas
import csv

with open("weather-data.csv") as file:
    data = csv.reader(file)
    for item in data:
        if item[2] != "condition":
            print(item[2])

data2 = pandas.read_csv("weather-data.csv")
print(data2.__len__())