from time import sleep

from tqdm import tqdm

from get_fill_dictionaries import *

with open("NER_spiel.txt") as file:
    NER_keep_dictionary = get_dictionary(file)
# NER = NER_keep_dictionary.copy()

with open("spiel_unigram.txt") as file:
    unigram_keep_dictionary = get_dictionary(file)
unigram = unigram_keep_dictionary.copy()

for key in tqdm(unigram_keep_dictionary):
    sleep(.1)
    if key in unigram:
        keeper = input("uni or ner " + key)
        if keeper:
            if keeper == "exit":
                break
            elif keeper == "toss":
                unigram.pop(key)
                print("Deleting key")
            else:
                if keeper == "ner":
                    NER_keep_dictionary[key] = unigram.pop(key)
                    print("will be saved")
                else:
                    print("nothing happened")
                    continue
        else:
            answer = input("uni or ner?" + key)
            if answer:
                if answer == "ner":
                    NER_keep_dictionary[key] = unigram.pop(key)
                    print("deleting")
                    continue
            print("nothing happened")

print("Saving progress")
filled_txts_with_dictionary("NER_spiel.txt", NER_keep_dictionary)
filled_txts_with_dictionary("spiel_unigram.txt", unigram)
