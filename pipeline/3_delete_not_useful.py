from tqdm import tqdm

from get_fill_dictionaries import *

with open("NER.txt") as file:
    NER_dictionary = get_dictionary(file)
NER_dictionary_copy = NER_dictionary.copy()

with open("spiel_unigram.txt") as file:
    spiel_dictionary = get_dictionary(file)
for key in tqdm(NER_dictionary):
    key_casefold = key.casefold()
    if key_casefold in NER_dictionary_copy and key_casefold in spiel_dictionary:
        NER_dictionary_copy.pop(key)

filled_txts_with_dictionary("NER.txt", NER_dictionary_copy)
