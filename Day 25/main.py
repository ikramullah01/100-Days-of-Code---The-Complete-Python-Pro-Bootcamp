# # with open("weather_data.csv") as data:
# #     contents = data.readlines()
# #     print(contents)
#
# # import csv
# #
# # with open("weather_data.csv") as data_file:
# #     data = csv.reader(data_file)
# #     temperature = []
# #     for row in data:
# #         if not row[1] == 'temp':
# #             temperature.append(int(row[1]))
# #         print(row[1])
# #     print(temperature)
#
# import pandas
# data = pandas.read_csv("weather_data.csv")
#
# # temperature = data["temp"].to_list()
# # average = sum(temperature)/len(temperature)
# # print(data['temp'].max())
# # print(average)
#
# sunday = data[data.day == "Sunday"]
# sunday_temp = sunday.temp[6]
# print(sunday_temp)

import pandas

data = pandas.read_csv("Central_Park_Squirrel_Census.csv")
fur_colors = data["Primary Fur Color"].unique()
squirrel_count = []
# print(type(data[data["Primary Fur Color"] == fur_colors[1]]))
for fur_color in fur_colors:
    f = data[data["Primary Fur Color"] == fur_color]
    count = f["Primary Fur Color"].count()
    squirrel_count.append(int(count))
new_csv = {
    "fur color": fur_colors,
    "count":squirrel_count
}

new_csv_dataFrame = pandas.DataFrame(new_csv)

new_csv_dataFrame.to_csv("new_csv.csv")

print(new_csv_dataFrame)