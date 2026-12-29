from time import sleep

from tqdm import tqdm

from get_fill_dictionaries import *

with open("cleaned_bigram.txt") as file:
    mixed = get_dictionary(file)
cleaned_bigram = mixed.copy()

with open("spiel_bigram.txt") as file:
    spiel_bigram = get_dictionary(file)

for key in tqdm(mixed):
    sleep(.1)
    if key in cleaned_bigram:
        keeper = input("keep or toss" + str(key))
        if keeper:
            if keeper == "exit":
                break
            elif keeper == "toss":
                cleaned_bigram.pop(key)
                print("Deleting key " + str(key))
            else:
                if keeper == "yes":
                    spiel_bigram[key] = cleaned_bigram.pop(key)
                    print(str(key) + " will be saved")
                else:
                    print("nothing happened")
                    continue
        else:
            answer = input("keep or toss" + str(key))
            if answer:
                if answer == "toss":
                    cleaned_bigram.pop(key)
                    print("Deleting key " + str(key))
                    continue
                else:
                    if answer == "yes":
                        spiel_bigram[key] = cleaned_bigram.pop(key)
                        print(str(key) + "will be saved")
                        continue
                    else:
                        print("nothing happened")
                        continue
            cleaned_bigram.pop(key)
            print("Tossing " + str(key))

print("Saving progress")
filled_txts_with_dictionary("cleaned_bigram.txt", cleaned_bigram)
filled_txts_with_dictionary("spiel_bigram.txt", spiel_bigram)