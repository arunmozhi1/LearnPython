import pandas
BASE_PATH = "PYTHON - PROJECTS/NATO/"
file = BASE_PATH + "nato_phonetic_alphabet.csv"

# #Loop through rows of a data frame
# for (index, row) in student_data_frame.iterrows():
#     #Access index and row
#     #Access row.student or row.score
#     pass

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
data = pandas.read_csv(file)
data_dict = {row.letter: row.code for (index, row) in data.iterrows()}

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
input_flag = True
while input_flag:
    try:
        user_input = list(input("Enter a word:").upper())
        invalid_letters = [i for i in user_input if i not in data_dict]
        if invalid_letters:
            raise ValueError(f"Input {user_input} contains invalid letters {invalid_letters}")
        else:
            input_flag = False
    except ValueError as error:
        print(error)
        input_flag = True

nato_phonetic_alphabet = [data_dict[letter] for letter in user_input if letter in data_dict]
print(f"NATO Phonetic Alphabet: {nato_phonetic_alphabet}")