from get_fill_dictionaries import *

months = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]

with open("cleaned_NE.txt") as file:
    NER_dictionary = get_dictionary(file)

with open("cleaned_unigram.txt") as file:
    unigram_dictionary = get_dictionary(file)

cleaned_unigram = unigram_dictionary.copy()
cleaned_NE = NER_dictionary.copy()

for word in NER_dictionary:
    if word in months:
        cleaned_NE.pop(word)

for word in unigram_dictionary:
    if word in months:
        cleaned_unigram.pop(word)

print(len(NER_dictionary))
print(len(cleaned_NE))
print(len(unigram_dictionary))
print(len(cleaned_unigram))
filled_txts_with_dictionary("cleaned_unigram.txt", cleaned_unigram)
filled_txts_with_dictionary("cleaned_NE.txt", cleaned_NE)
