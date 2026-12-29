from get_fill_dictionaries import *

with open("NE_last_version.txt") as file:
    NE_last_version = get_dictionary(file)

with open("NER_spiel.txt") as file:
    NER_spiel = get_dictionary(file)
# findout why NE_last_version doesnt work
z = {**NE_last_version, **NER_spiel}

filled_txts_with_dictionary("NER_spiel.txt", z)
