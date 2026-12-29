from get_fill_dictionaries import *
with open("cleaned_bigram.txt") as file:
    bigram = get_dictionary(file)
with open("spiel_unigram.txt") as file:
    spiel_unigram = get_dictionary(file)
cleaner_dictionary = dict()
for (word1, word2) in bigram:
    if word1 in spiel_unigram or word2 in spiel_unigram:
        cleaner_dictionary[(word1, word2)] = bigram[(word1, word2)]

filled_txts_with_dictionary("spiel_bigram.txt", cleaner_dictionary)