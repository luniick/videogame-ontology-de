from time import sleep

from tqdm import tqdm

from get_fill_dictionaries import *

with open("cleaned_unigram.txt") as file:
    mixed = get_dictionary(file)
mixed_copy = mixed.copy()

with open("NER_spiel.txt") as file:
    NER_keep_dictionary = get_dictionary(file)

with open("spiel_unigram.txt") as file:
    unigram_keep_dictionary = get_dictionary(file)

for key in tqdm(mixed):
    sleep(.1)
    if key in mixed_copy:
        keeper = input("uni or ner " + key)
        if keeper:
            if keeper == "exit":
                break
            elif keeper == "toss":
                mixed_copy.pop(key)
                print("Deleting key")
            else:
                if keeper == "uni":
                    unigram_keep_dictionary[key] = mixed_copy.pop(key)
                    print("will be saved")
                elif keeper == "ner":
                    NER_keep_dictionary[key] = mixed_copy.pop(key)
                    print("will be saved")
                else:
                    print("nothing happened")
                    continue
        else:
            answer = input("uni or ner?" + key)
            if answer:
                if answer == "uni":
                    unigram_keep_dictionary[key] = mixed_copy.pop(key)
                    print("will be saved")
                    continue
                elif answer == "ner":
                    NER_keep_dictionary[key] = mixed_copy.pop(key)
                    print("will be saved")
                    continue
                else:
                    print("nothing changed")
                    continue
            mixed_copy.pop(key)
            print("No keeper specified, deleting all occurrences...")

print("Saving progress")
filled_txts_with_dictionary("cleaned_unigram.txt", mixed_copy)
filled_txts_with_dictionary("NER_spiel.txt", NER_keep_dictionary)
filled_txts_with_dictionary("spiel_unigram.txt", unigram_keep_dictionary)
