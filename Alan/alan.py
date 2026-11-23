age = 20
if age < 12:
    print("Child ticket.")
else:
    print("Adult ticket.")

is_student = True
if is_student == False:
    print("Student discount.")

day = "Wen"
if day == "Sat":
    print("Weekend price.")
else:
    print("Weekday price.")

language = "English"
if language == "English":
    print("Hello!")
elif language == "Polish":
    print("Cześć!")
elif language == "Spanish":
    print("Hola!")
elif language == "German":
    print("Hallo!")
elif language == "Turkish":
    print("Merhaba!")
else:
    print("I do not speak this language yet.")


word = "fly"
letters = tuple(word)
irregular_dictionary = {"child": "children", "mouse": "mice", "goose": "geese"}
if word in irregular_dictionary:
    print(irregular_dictionary[word])
elif letters[-1] in ("s", "x", "z"):
    print(word + "es")
elif letters[-1] == "y" and letters[-2] not in ("a", "e", "i", "o", "u"):
    print(word[:-1] + "ies")
else:
    print(word + "s")