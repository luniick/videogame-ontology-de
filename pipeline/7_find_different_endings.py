import re

from tqdm import tqdm
from get_fill_dictionaries import *

with open("NER.txt") as file:
    unigram = get_dictionary(file)
unigram_copy = unigram.copy()
with open("spiel_unigram.txt") as file:
    spiel_unigram = get_dictionary(file)
spiel_unigram_copy = spiel_unigram.copy()
for word in tqdm(spiel_unigram):
    word = re.sub(r"[)\"(]", "", word)
    word_to_check = word[:-1]
    for word_ in unigram:
        if word_ in unigram_copy:
            word_to_compare = re.sub(r"[)\"(]", "", word_)
            if re.match(rf'(^{word_to_check}[e]?[de]?[nrs]?$)', word_to_compare, flags=re.IGNORECASE):
                spiel_unigram_copy[word_] = unigram_copy.pop(word_)

filled_txts_with_dictionary("NER.txt", unigram_copy)
filled_txts_with_dictionary("spiel_unigram.txt", spiel_unigram_copy)
