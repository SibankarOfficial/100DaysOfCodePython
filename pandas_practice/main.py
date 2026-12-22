import pandas as pd
import numpy as np



# index = [["a",1],["b",2]]
# lebel =["letter","num"]
# list_dict = {"name":["raju","ruma","krisna","siba"],"age":[12,14,np.nan,19], "height":[60,np.nan,45,67], "weight":[60,45,np.nan,65], "gender":["male",np.nan,"male","male"]}
# dict = {"name":"raju",
#         "age":20,
#         "weight":"65kg"}
# dict_list = [{"name":"raju",
#         "age":20,
#         "weight":"65kg"},{"name":"ruma",
#         "age":26,
#         "weight":"65kg"},{"name":"kaju",
#         "age":50,
#         "weight":"65kg"}]






# series = pd.Series(dict)


# data_frame = pd.DataFrame(list_dict)
# data_frame["class"] = ["1st","2nd","3rd"]
##selection
# col_num = data_frame[["num","class"]]
# print(col_num)
#remove data
# modified_data_frame = data_frame.drop(2)
# print(modified_data_frame)


##selecting row
# loc = data_frame.loc[[0,1]][["letter","class"]]
# cut_out_table = data_frame.loc[[2,3]][["name","age","gender"]]
# print(cut_out_table)


#condition selection
# mod_table = data_frame[(data_frame["age"] > 15) & (data_frame["height"] > 60)]

#missing data
# .isna()
# .dropna()
# .fillna()
#1. is there any missing value
# data_frame.isna()
# ## 2. how many
# data_frame.isna().sum()
# ## 3. not null row
# data_frame.dropna(thresh=4)
# ## 4. fill nan
# fill_values = {"name":"kaju","age":80, "height":100, "weight": 69, "gender":"female"}
# data_frame.fillna(value=fill_values)

# print(data_frame.fillna(value=fill_values))


#marge df

# employees = pd.DataFrame({"employee_id":[1,2,3,4,5],"name":["raju","ruma","kaju","krisna","sona"],"designation":["it","bpo","health","it","hospital"]})

# salaries = pd.DataFrame({"employee_id":[1,2,3,6,7],"salary":[10000,20000,30000,25000,40000],"bonus":[1000,2000,3000,4000,5000]})

# # merges_df = pd.merge(employees,salaries, on="employee_id", how="right")

# # print(merges_df)

# #concatination
# contact_df = pd.concat([employees,salaries], axis=1)
# print(contact_df)

#join df
# df1 = pd.DataFrame({"name":["raju","kaju","ruma"]},index=[1,2,3])
# df2 = pd.DataFrame({"score":[10,20,30]},index=[1,2,3])

# new_df = df1.join(df2, how="outer")
# print(new_df)


#group by

data = {
    'Category': ['A', 'B', 'A', 'B', 'A', 'B', 'A', 'B'],
    'Store': ['S1', 'S1', 'S2', 'S2', 'S1', 'S2', 'S2', 'S1'],
    'Sales': [100, 200, 150, 250, 120, 180, 200, 300],
    'Quantity': [10, 15, 12, 18, 8, 20, 15, 25],
    'Date': pd.date_range('2023-01-01', periods=8)
}
df = pd.DataFrame(data)

# group_cat = df.groupby("Category")
# store_group = df.groupby("Store")
# multi_groupby = df.groupby(["Store","Category"])
# for i,j in group_cat:
#     print(i)
#     print(j)

# #multiply groupby
# total_sales = multi_groupby["Sales"].sum()
# print(total_sales)

mean = df["Quantity"].mean()

print(df.columns)