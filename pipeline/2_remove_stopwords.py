from nltk.corpus import stopwords

from get_fill_dictionaries import *

german_stop_words = stopwords.words('german')

cleaned_unigram = {}
cleaned_NE = {}

with open("cleaned_NE.txt") as file:
    NER_dictionary = get_dictionary(file)

with open("cleaned_unigram.txt") as file:
    unigram_dictionary = get_dictionary(file)

for word in NER_dictionary:
    word1 = word.lower()
    if word1 not in german_stop_words:
        cleaned_NE[word] = NER_dictionary[word]

for word in unigram_dictionary:
    word1 = word.lower()
    if word1 not in german_stop_words:
        cleaned_unigram[word] = unigram_dictionary[word]

print(len(NER_dictionary))
print(len(cleaned_NE))
print(len(unigram_dictionary))
print(len(cleaned_unigram))
filled_txts_with_dictionary("cleaned_unigram.txt", cleaned_unigram)
filled_txts_with_dictionary("cleaned_NE.txt", cleaned_NE)
