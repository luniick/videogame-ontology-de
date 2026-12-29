from get_fill_dictionaries import *

spiel = "spiel"
computer = "computer"
tech = "tech"
video = "video"
konsole = "konsole"
play = "play"
game = "game"
simulat = "simulat"

lista = [spiel, computer, tech, video, konsole, play, game, simulat]

with open("cleaned_NE.txt") as file:
    NER_dictionary = get_dictionary(file)

with open("cleaned_unigram.txt") as file:
    unigram_dictionary = get_dictionary(file)

cleaned_unigram = {}
cleaned_NE = {}

new_NE = NER_dictionary.copy()
new_unigram = unigram_dictionary.copy()

for word in NER_dictionary:
    for word1 in lista:
        if word in new_NE:
            if word1 in word.lower():
                cleaned_NE[word] = NER_dictionary[word]
                new_NE.pop(word)

for word in unigram_dictionary:
    for word1 in lista:
        if word in new_unigram:
            if word1 in word.lower():
                cleaned_unigram[word] = unigram_dictionary[word]
                new_unigram.pop(word)

filled_txts_with_dictionary("spiel_unigram.txt", cleaned_unigram)
filled_txts_with_dictionary("NER_spiel.txt", cleaned_NE)
filled_txts_with_dictionary("cleaned_unigram.txt", new_unigram)
filled_txts_with_dictionary("cleaned_NE.txt", new_NE)
