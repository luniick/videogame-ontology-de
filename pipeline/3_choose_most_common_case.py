from tqdm import tqdm

from get_fill_dictionaries import *

with open("unigram.txt") as file:
    NER_dictionary = get_dictionary(file)
NER_dictionary_copy = NER_dictionary.copy()
NER_dictionary_keys = list(NER_dictionary.keys())
already_merged = set()

for key in tqdm(NER_dictionary):
    key_casefold = key.casefold()
    if key_casefold in already_merged:
        continue
    occurrences = [k for k in NER_dictionary_keys if k.casefold() == key_casefold]
    if len(occurrences) > 1:
        already_merged.add(key_casefold)
        keeper = occurrences[0]
        for occurrence in occurrences:
            if NER_dictionary[occurrence] > NER_dictionary[keeper]:
                keeper = occurrence
        NER_dictionary_copy[keeper] = NER_dictionary[keeper]
        for occurrence in occurrences:
            if keeper != occurrence and occurrence in NER_dictionary_copy:
                NER_dictionary_copy[keeper] += NER_dictionary_copy.pop(occurrence)

filled_txts_with_dictionary("unigram.txt", NER_dictionary_copy)
