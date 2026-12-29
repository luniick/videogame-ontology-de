from tqdm import tqdm

from get_fill_dictionaries import *

with open("unigram.txt") as file:
    unigram = get_dictionary(file)
unigram_copy = unigram.copy()
with open("spiel_unigram.txt") as file:
    NER = get_dictionary(file)

common_dictionary = {}
for key in tqdm(unigram):
    key_case = key.casefold()
    if key_case in NER and key in unigram_copy:
        unigram_copy.pop(key)
        for key2 in unigram_copy:
            if key2.casefold() == key_case:
                unigram_copy.pop(key2)
                break

print("Saving progress")
filled_txts_with_dictionary("unigram.txt", unigram_copy)
# filled_txts("NER.txt", NER)
# filled_txts("mixed_NE_unigram.txt", common_dictionary)
