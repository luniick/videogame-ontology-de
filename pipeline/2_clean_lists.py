from get_fill_dictionaries import *

# with open("NER.txt") as file:
#    NER_dictionary = get_dictionary(file)
#with open("unigram.txt") as file:
#    unigram_dictionary = get_dictionary(file)
with open("bigram.txt") as file:
    bigram_dictionary = get_dictionary(file)
cleaner_dictionary = {}
for (word1, word2) in bigram_dictionary:
    if word1.isalpha() and word2.isalpha():
        cleaner_dictionary[(word1, word2)] = bigram_dictionary[(word1, word2)]

#for word in unigram_dictionary:
#    if word.isalpha() and len(word) > 1:
#        cleaner_dictionary[word] = unigram_dictionary[word]
filled_txts_with_dictionary("cleaned_bigram.txt", cleaner_dictionary)
