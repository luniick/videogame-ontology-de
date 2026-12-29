from tqdm import tqdm

from get_fill_dictionaries import *

with open("unigram.txt") as file:
    mixed = get_dictionary(file)
mixed_copy = mixed.copy()

with open("NER_spiel.txt") as file:
    NER_keep_dictionary = get_dictionary(file)

with open("spiel_unigram.txt") as file:
    unigram_keep_dictionary = get_dictionary(file)

for key in tqdm(mixed):
    if key in mixed_copy:
        key_caseless = key.casefold()
        if key_caseless in unigram_keep_dictionary or key_caseless in NER_keep_dictionary:
            mixed_copy.pop(key)

filled_txts_with_dictionary("unigram.txt", mixed_copy)
