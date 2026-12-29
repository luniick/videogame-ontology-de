from get_fill_dictionaries import *
from re import search

with open("semantic_net/Benachrichtigung.txt") as file:
    benachrichtigung = get_list(file)
with open("cleaned_unigram.txt") as file:
    unigram = get_dictionary(file)
copy_unigram = unigram.copy()
for word in unigram:
    if search("nachricht", word) or search("Nachricht", word):
        #print(word)
        copy_unigram.pop(word)
        benachrichtigung.append(word)
benachrichtigung = list(set(benachrichtigung))
filled_txts_with_dictionary("cleaned_unigram.txt", copy_unigram)
filled_txts_with_list("semantic_net/Benachrichtigung.txt", benachrichtigung)
