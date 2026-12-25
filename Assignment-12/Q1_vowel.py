def check_character():
    ch = input("Enter one character: ")

    if ch in "aeiouAEIOU":
        print("Vowel")
    else:
        print("Consonant")

check_character()