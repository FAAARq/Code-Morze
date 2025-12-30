import pandas as pd

data = pd.read_csv(
    "morse.csv",
    header=None,
    names=["letter", "morse"]
)

dict_letter_to_morse = dict(zip(data["letter"], data["morse"]))
dict_morse_to_letter = dict(zip(data["morse"], data["letter"]))

#Кодировка
def coded_word(word: str) ->str:
    cod_word = ""
    upper_word = word.upper()
    for letter in upper_word:
        if letter == " ":
            cod_word += " "
        elif letter in dict_letter_to_morse:
            cod_word += dict_letter_to_morse[letter]
    return cod_word

# print(coded_word("Hello I am Erik"))


def decode_word(word: str) -> str:
    decoded_word = ""
    word_list = word.split(" ")
    for letter in word_list:
        if letter in dict_morse_to_letter:
            decoded_word += dict_morse_to_letter[letter]
        elif "" in word_list:
            decoded_word += " "
    return decoded_word

# print(decode_word(".... . .-.. .-.. ---  ..  .- --  . .-. .. -.- "))

