# deutsch
# russisch
# polnisch
# brasil
# europäi
# amerika
# englisch

from get_fill_dictionaries import *

with open("cleaned_NE.txt") as file:
    NER_dictionary = get_dictionary(file)

with open("cleaned_unigram.txt") as file:
    unigram_dictionary = get_dictionary(file)

# with open("bigram.txt") as file:
#    bigram_dictionary = get_dictionary(file)

laender = ["deutsch", "russisch", "polnisch", "brasil", "europäi", "amerika", "englisch"]

cleaned_NE = NER_dictionary.copy()
# for word in NER_dictionary:
#    if word not in laender:
#        cleaned_NE[word] = NER_dictionary[word]

for word in laender:
    word = word.lower()
    for word1 in NER_dictionary:
        word2 = word1.lower()
        if word1 in cleaned_NE:
            if word in word2:
                cleaned_NE.pop(word1)

cleaned_unigram = unigram_dictionary.copy()
# for word in unigram_dictionary:
#    if word not in laender:
#        cleaned_unigram[word] = unigram_dictionary[word]

for word in laender:
    word = word.lower()
    for word1 in unigram_dictionary:
        word2 = word1.lower()
        if word1 in cleaned_unigram:
            if word in word2:
                cleaned_unigram.pop(word1)

# cleaned_bigram = bigram_dictionary.copy()
# for word in laender:
#    word = word.lower()
#    for (a,b) in bigram_dictionary:
#        a1 = a.lower()
#        a2 = a.lower()
#        if (a,b) in cleaned_bigram:
#            if a1.startswith(word[:-1]) or a2.startswith(word[:-1]):
#                cleaned_bigram.pop((a,b))
print(len(unigram_dictionary))
print(len(cleaned_unigram))
print(len(NER_dictionary))
print(len(cleaned_NE))
filled_txts_with_dictionary("cleaned_unigram.txt", cleaned_unigram)
filled_txts_with_dictionary("cleaned_NE.txt", cleaned_NE)
# filled_txts("cleaner_bigram.txt", bigram_dictionary)
