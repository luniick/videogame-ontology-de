from get_fill_dictionaries import *


with open("NER.txt") as file:
    NER_dictionary = get_dictionary(file)

filled_txts_with_dictionary("NER_2.txt", NER_dictionary)
