with open("./Input/Names/invited_names.txt") as name_file:
    names = name_file.readlines()

with open("./Input/Letters/starting_letter.txt") as letter_file:
    letter = letter_file.read()
    for name in names:
        striped_name = name.strip()
        new_letter = letter.replace("[name]", striped_name)
        with open(f"Output/ReadyToSend/letter_for_{striped_name}.docx", mode="w") as ready_letter:
            ready_letter.write(new_letter)

