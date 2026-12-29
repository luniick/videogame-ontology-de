import ast


def filled_txts_with_dictionary(file, dictionary):
    f = open(file, "w")
    f.write(str(dictionary))
    f.close()


def filled_txts_with_list(file, lista):
    f = open(file, "w")
    for word in lista:
        f.write("%s\n" % word)
    f.close()


def get_dictionary(file):
    dictionary = file.read()
    dictionary = ast.literal_eval(dictionary)
    dictionary = dict(sorted(dictionary.items(),
                             key=lambda item: item[1],
                             reverse=True))
    return dictionary


def get_list(file):
    file = file.readlines()
    lista = []
    for line in file:
        lista.append(line.strip("\n"))
    return lista


def load_dictionary(file):
    with open(file) as file:
        return get_dictionary(file)
