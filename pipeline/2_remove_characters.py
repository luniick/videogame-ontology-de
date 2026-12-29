from tqdm import tqdm

from get_fill_dictionaries import *

with open("NER.txt") as file:
    NER_dictionary = get_dictionary(file)
NER_dictionary_copy = NER_dictionary.copy()
NER_dictionary_keys = list(NER_dictionary.keys())

for key in tqdm(NER_dictionary):
    word = key.strip("|=$.…,‘')][͡:;}+{><(´`^°!/\"\\?“&")
    word = word.strip()
    if len(word) <= 1:
        NER_dictionary_copy.pop(key)
        continue
    if word == key:
        continue
    occurrences = [k for k in NER_dictionary_keys if word == k.strip("…|=$.,‘')][͡:;}+{><(´`^°!/\"\\?“&")]
    if len(occurrences) > 1:
        NER_dictionary_copy[word] = NER_dictionary[occurrences[0]]
        for occurrence in occurrences[1:]:
            if occurrence in NER_dictionary_copy:
                NER_dictionary_copy[word] += NER_dictionary_copy.pop(occurrence)
    else:
        NER_dictionary_copy[word] = NER_dictionary_copy.pop(key)

filled_txts_with_dictionary("NER.txt", NER_dictionary_copy)
