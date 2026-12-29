from get_fill_dictionaries import *

NER_dictionary = load_dictionary("cleaned_NE.txt")
unigram_dictionary = load_dictionary("cleaned_unigram.txt")
spiel_NER = load_dictionary("NER_spiel.txt")
spiel_unigram = load_dictionary("spiel_unigram.txt")

for word in spiel_NER:
    if word in NER_dictionary:
        NER_dictionary.pop(word)

for word in spiel_unigram:
    if word in unigram_dictionary:
        unigram_dictionary.pop(word)

filled_txts_with_dictionary("cleaned_unigram.txt", unigram_dictionary)
filled_txts_with_dictionary("cleaned_NE.txt", NER_dictionary)
