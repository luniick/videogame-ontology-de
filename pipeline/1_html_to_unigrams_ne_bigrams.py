import os
import codecs
from bs4 import BeautifulSoup
import spacy
from nltk.corpus import stopwords
import re
from collections import Counter
from itertools import islice
from get_fill_dictionaries import *

NER_dictionary = {}
NER = spacy.load("de_core_news_sm")
german_stop_words = stopwords.words('german')

unigram_dictionary = {}
bigram_dictionary = {}

directory = os.fsencode("VideoSpieleData/de.wikipedia.org/wiki")


def extract_NER(text):
    text1 = NER(text)
    for word in text1.ents:
        if word.text in NER_dictionary:
            NER_dictionary[word.text] += 1
        else:
            NER_dictionary[word.text] = 1


def extract_unigram(text):
    counts = Counter(text.split(" "))
    words_cleaned = {word: counts[word] for word in counts if len(word) > 1 for letter in word if letter.isalpha()}
    count_without_stopwords = {key: counts[key] for key in words_cleaned if key.lower() not in german_stop_words}
    for word in count_without_stopwords:
        if word in unigram_dictionary:
            unigram_dictionary[word] += count_without_stopwords[word]
        else:
            unigram_dictionary[word] = count_without_stopwords[word]


def extract_bigram(text):
    words = re.findall(r"\w+", text)
    count_bigram = Counter(zip(words, islice(words, 1, None)))
    cleaned_word = {(a, b): count_bigram[(a, b)] for (a, b) in count_bigram for letter in a if letter.isalpha() for
                    letra in b if letra.isalpha()
                    and a.lower() not in german_stop_words and b not in german_stop_words}
    for word in cleaned_word:
        if word in bigram_dictionary:
            bigram_dictionary[word] += count_bigram[word]
        else:
            bigram_dictionary[word] = count_bigram[word]


def get_text(f):
    html = f.read()
    soup = BeautifulSoup(html, features="html.parser")
    for script in soup(["script", "style"]):
        script.decompose()
    strips = list(soup.stripped_strings)
    return strips


def extract_terms(text):
    extract_NER(text)
    extract_unigram(text)
    extract_bigram(text)


for file in os.listdir(directory):
    filename = os.fsdecode(file)
    print(filename)
    f = codecs.open(f"VideoSpieleData/de.wikipedia.org/wiki/{filename}", "r", "utf-8")
    text = ' '.join([str(item) for item in get_text(f)])
    extract_terms(text)

directory = os.fsencode("VideoSpieleData/www.game.de/themen/kulturgut-digitale-spiele-uebersicht/spielgeschichte")
for file in os.listdir(directory):
    filename = os.fsdecode(file)
    print(filename)
    f = codecs.open(
        f"VideoSpieleData/www.game.de/themen/kulturgut-digitale-spiele-uebersicht/spielgeschichte/{filename}", "r",
        "utf-8")
    text = ' '.join([str(item) for item in get_text(f)])

    extract_terms(text)

directory = os.fsencode("VideoSpieleData/www.gamestar.de/artikel")
for file in os.listdir(directory):
    filename = os.fsdecode(file)
    print(filename)
    f = codecs.open(f"VideoSpieleData/www.gamestar.de/artikel/{filename}", "r", "utf-8")
    text = ' '.join([str(item) for item in get_text(f)])

    extract_terms(text)

directory = os.fsencode("VideoSpieleData/www.videospielgeschichten.de")
for file in os.listdir(directory):
    filename = os.fsdecode(file)
    print(filename)
    f = codecs.open(f"VideoSpieleData/www.videospielgeschichten.de/{filename}", "r", "utf-8")
    text = ' '.join([str(item) for item in get_text(f)])

    extract_terms(text)

filled_txts_with_dictionary("unigram.txt", unigram_dictionary)
filled_txts_with_dictionary("bigram.txt", bigram_dictionary)
filled_txts_with_dictionary("NER.txt", NER_dictionary)
