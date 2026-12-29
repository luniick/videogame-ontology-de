from get_fill_dictionaries import *

NER_dictionary = load_dictionary("cleaned_NE.txt")
unigram_dictionary = load_dictionary("cleaned_unigram.txt")
spiel_NER = load_dictionary("NER_spiel.txt")
spiel_unigram = load_dictionary("spiel_unigram.txt")


def normalize_keyname(key):
    return key.lower()


after_unigram = {normalize_keyname(key): value for key, value in unigram_dictionary.items()}
after_unigram_spiel = {normalize_keyname(key): value for key, value in spiel_unigram.items()}
after_NER = {normalize_keyname(key): value for key, value in NER_dictionary.items()}
after_NER_spiel = {normalize_keyname(key): value for key, value in spiel_NER.items()}

filled_txts_with_dictionary("cleaned_unigram.txt", after_unigram)
filled_txts_with_dictionary("cleaned_NE.txt", after_NER)
filled_txts_with_dictionary("NER_spiel.txt", after_NER_spiel)
filled_txts_with_dictionary("spiel_unigram.txt", after_unigram_spiel)
