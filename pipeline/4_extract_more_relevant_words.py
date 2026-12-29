# entwickl
# battle
# tech
# control
# software
# design
# computer

from get_fill_dictionaries import *

lista = ["entwickl", "battle", "tech", "control", "software", "design", "computer", "game"]

with open("cleaned_NE.txt") as file:
    NER_dictionary = get_dictionary(file)

with open("cleaned_unigram.txt") as file:
    unigram_dictionary = get_dictionary(file)

with open("spiel_unigram.txt") as file:
    spiel_unigram_dictionary = get_dictionary(file)

with open("NER_spiel.txt") as file:
    spiel_NE_dictionary = get_dictionary(file)

new_NE = NER_dictionary.copy()
new_unigram = unigram_dictionary.copy()

print(len(spiel_NE_dictionary))
print(len(spiel_unigram_dictionary))
for word in NER_dictionary:
    for word1 in lista:
        if word in new_NE:
            word2 = word.lower()
            if word2.startswith(word1) and word not in spiel_NE_dictionary:
                spiel_NE_dictionary[word] = NER_dictionary[word]
                new_NE.pop(word)

for word in unigram_dictionary:
    for word1 in lista:
        if word in new_unigram:
            word2 = word.lower()
            if word2.startswith(word1) and word not in spiel_unigram_dictionary:
                spiel_unigram_dictionary[word] = unigram_dictionary[word]
                new_unigram.pop(word)

print(len(NER_dictionary))
print(len(new_NE))
print(len(unigram_dictionary))
print(len(new_unigram))
print(len(spiel_NE_dictionary))
print(len(spiel_unigram_dictionary))
filled_txts_with_dictionary("spiel_unigram.txt", spiel_unigram_dictionary)
filled_txts_with_dictionary("NER_spiel.txt", spiel_NE_dictionary)
filled_txts_with_dictionary("cleaned_unigram.txt", new_unigram)
filled_txts_with_dictionary("cleaned_NE.txt", new_NE)
