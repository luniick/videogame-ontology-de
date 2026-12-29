import unicodedata as ud

from tqdm import tqdm

from get_fill_dictionaries import *

latin_letters = {}


def is_latin(uchr):
    try:
        return latin_letters[uchr]
    except KeyError:
        return latin_letters.setdefault(uchr, 'LATIN' in ud.name(uchr))


def only_roman_chars(unistr):
    return all(is_latin(uchr)
               for uchr in unistr
               if uchr.isalpha())


with open("cleaned_unigram.txt") as file:
    NER_dictionary = get_dictionary(file)
NER_dictionary_copy = NER_dictionary.copy()

for key in tqdm(NER_dictionary):
    if key[0].isnumeric() or key[1].isnumeric():
        NER_dictionary_copy.pop(key)

filled_txts_with_dictionary("cleaned_unigram.txt", NER_dictionary_copy)
