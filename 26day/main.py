## list comprehention
## new_list = [new_item for item in list if test]

##square numbers
# numbers = [1,2,3,4,5,6]
# square_numbers = []
# for n in numbers:
#     new_num = n *n
#     square_numbers.append(new_num)

# square_numbers = [n*n for n in numbers]


# numbers = [9, 0, 32, 8, 2, 8, 64, 29, 42, 99]
# even_numbers = [n for n in numbers if n%2 == 0]
# print(even_numbers)

# names = ["raju", "kaju", "rumaaa","jhumaaa"]
# title_case_name = [name.upper() for name in names if len(name) > 4]
# print(title_case_name)

# name = "sibankar"
# name_letters = [letter for letter in name]
# # for n in name:
# #     letter = n
# #     name_letters.append(n)

# print(name_letters)

## dictionary comprehention
## create a dictionary student name with random score
# import random
# names = ["raju", "kaju", "rumaaa","jhumaaa"]
# # create_dict_from_list = {new_key:new_value for item in list}
# # create_dict_from_dict = {new_key:new_value for (key,value) in dict.items() if test}
# score_dict = {student:random.randint(1,100) for student in names}
# passed_students = {student:score for (student,score) in score_dict.items() if score >= 50}
# print(score_dict)
# print(passed_students)


# sentence = "What is the Airspeed Velocity of an Unladen Swallow?"

# word_letters_dict = {word:len(word) for word in sentence.split()}
# print(word_letters_dict)
import pandas



# student_dict = {"students":["raju","kaju","ruma","siba"],
#                 "score":[12,44,33,89]}

# # for (key,value) in student_dict.items():
# #     print(key,value)

# student_dataframe = pandas.DataFrame(student_dict)
# print(student_dataframe)

# # for (key,value) in student_dataframe.items():
# #     print(value)

# for (index,row) in student_dataframe.iterrows():
#     if row.students == "raju":
#         print(row.score)



# user_input = input("write a word")
# input_words = [letter for letter in user_input]
# word_dict = {"alphabet":["a","b","c","d"],
#              "word":["alpha","beta","chutia","donkey"]}
# dataframe = pandas.DataFrame(word_dict)

# for letter in input_words:
#     for (index,row) in dataframe.iterrows():
#         if letter == row.alphabet:
#             print(f"{row.alphabet} = {row.word}")


data = pandas.read_csv("nato_phonetic_alphabet.csv")
nato_dict = {row.letter:row.code for (index,row) in data.iterrows()}
user_input = input("write a word").upper()
input_words = [letter for letter in user_input]

result_list = [nato_dict[item] for item in input_words]
print(result_list)    
