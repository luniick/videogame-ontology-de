from tqdm import tqdm

from get_fill_dictionaries import *

with open("NER.txt") as file:
    NER_dictionary = get_dictionary(file)
NER_dictionary_copy = NER_dictionary.copy()
NER_dictionary_keys = list(NER_dictionary.keys())

with open("NER_temp.txt") as file:
    NER_keep_dictionary = get_dictionary(file)

for key in tqdm(NER_dictionary):
    key_casefold = key.casefold()
    occurrences = [k for k in NER_dictionary_keys if k.casefold() == key_casefold]
    if len(occurrences) > 1:
        print(occurrences)
        keeper = input("Which to keep")
        if keeper == "exit":
            break
        if keeper:
            if int(keeper) < len(occurrences):
                keeper = occurrences.pop(int(keeper))
            else:
                print("Keeper not correct, will keep everything.")
                continue
        else:
            answer = input("Are you sure no keeper?")
            if answer == "simon":
                print("No keeper specified, deleting all occurrences...")
            else:
                print("keeping all")
                continue
        for occurrence in occurrences:
            if occurrence in NER_dictionary_copy:
                if keeper:
                    NER_dictionary_copy[keeper] += NER_dictionary_copy.pop(occurrence)
                else:
                    NER_dictionary_copy.pop(occurrence)
        if keeper in NER_dictionary_copy:
            NER_keep_dictionary[keeper] = NER_dictionary_copy[keeper]
            NER_dictionary_copy.pop(keeper)

print("Saving progress")
filled_txts_with_dictionary("NER.txt", NER_dictionary_copy)
filled_txts_with_dictionary("NER_temp.txt", NER_keep_dictionary)
