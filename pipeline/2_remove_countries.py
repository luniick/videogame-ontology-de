from get_fill_dictionaries import *

with open("cleaned_NE.txt") as file:
    NER_dictionary = get_dictionary(file)

with open("cleaned_unigram.txt") as file:
    unigram_dictionary = get_dictionary(file)

# with open("bigram.txt") as file:
#    bigram_dictionary = get_dictionary(file)

laender = ["Abchasien", "Afghanistan", "Ägypten", "Albanien", "Algerien", "Andorra", "Angola", "Anguilla", "Antarktis",
           "Antigua und Barbuda", "Äquatorialguinea", "Argentinien",
           "Arktis", "Armenien", "Aruba", "Aserbaidschan", "Äthiopien", "Australien", "Azoren", "Bahamas", "Bahrain",
           "Bangladesch", "Barbados", "Belarus", "Belgien", "Belize",
           "Benin", "Bhutan", "Bolivien", "Bosnien und Herzegowina", "Botsuana", "Brasilien", "Brunei", "Bulgarien",
           "Burkina Faso", "Birma", "Burma", "Burundi", "Chile", "China",
           "Cookinseln", "Costa Rica", "Dänemark", "Demokratische Republik Kongo", "Deutschland", "Dominica",
           "Dominikanische Republik", "Dschibuti", "Ecuador", "Elfenbeinküste",
           "El Salvador", "Eritrea", "Estland", "Eswatini", "Falklandinseln", "Fidschi", "Finnland",
           "Föderierte Staaten von Mikronesien", "Frankreich", "Französisch-Polynesien",
           "Französisch-Guayana", "Gabun", "Gambia", "Georgien", "Ghana", "Grenada", "Griechenland", "Großbritannien",
           "Grönland", "Guadeloupe", "Guatemala", "Guinea",
           "Guinea-Bissau", "Guyana", "Haiti", "Honduras", "Indien", "Indonesien", "Irak", "Iran", "Irland", "Island",
           "Israel", "Italien", "Jamaika", "Japan", "Jemen", "Jordanien",
           "Kambodscha", "Kamerun", "Kanada", "Kap Verde", "Kasachstan", "Katar", "Kenia", "Kirgisistan", "Kiribati",
           "Kolumbien", "Komoren", "Kongo", "Kroatien", "Kuba", "Kuwait",
           "Kosovo", "Laos", "Lesotho", "Lettland", "Libanon", "Liberia", "Libyen", "Liechtenstein", "Litauen",
           "Luxemburg", "Madagaskar", "Madeira", "Malawi", "Malaysia", "Malediven",
           "Mali", "Malta", "Marokko", "Marshallinseln", "Martinique", "Mauretanien", "Mauritius", "Mexiko",
           "Mikronesien", "Moldau", "Monaco", "Mongolei", "Montenegro", "Mosambik",
           "Myanmar", "Namibia", "Nauru", "Nepal", "Neuseeland", "Nicaragua", "Niederlande", "Niederländische Antillen",
           "Niger", "Nigeria", "Nordkorea", "Nordmazedonien", "Nordzypern",
           "Norwegen", "Oman", "Österreich", "Osttimor", "Pakistan", "Palau", "Palästina", "Panama", "Papua-Neuguinea",
           "Paraguay", "Peru", "Philippinen", "Polen", "Portugal",
           "Puerto Rico", "Réunion", "Ruanda", "Rumänien", "Russland", "Saint Kitts und Nevis", "Saint Lucia",
           "Saint Pierre und Miquelon", "Saint Vincent und die Grenadinen",
           "Salomonen", "Sambia", "Samoa", "San Marino", "São Tomé und Príncipe", "Saudi-Arabien", "Schweden",
           "Schweiz", "Senegal", "Serbien", "Seychellen", "Sierra Leone", "Singapur",
           "Simbabwe", "Slowakei", "Slowenien", "Somalia", "Spanien", "Sri Lanka", "Südafrika", "Sudan", "Südkorea",
           "Südsudan", "Suriname", "Syrien", "Tadschikistan", "Taiwan", "Tansania",
           "Thailand", "Togo", "Tokelau", "Tonga", "Trinidad und Tobago", "Tschad", "Tschechien", "Tunesien", "Türkei",
           "Turkmenistan", "Tuvalu", "Uganda", "Ukraine", "Ungarn", "USA",
           "Uruguay", "Usbekistan", "Vanuatu", "Vatikan", "Venezuela", "Vereinigte Arabische Emirate",
           "Vereinigtes Königreich", "Vereinigte Staaten von Amerika", "Vietnam",
           "Wallis und Futuna", "Westsahara", "Zentralafrikanische Republik", "Zypern"]

cleaned_NE = NER_dictionary.copy()
# for word in NER_dictionary:
#    if word not in laender:
#        cleaned_NE[word] = NER_dictionary[word]

for word in laender:
    word = word.lower()
    for word1 in NER_dictionary:
        word2 = word1.lower()
        if word1 in cleaned_NE:
            if word2.startswith(word[:-1]):
                cleaned_NE.pop(word1)

cleaned_unigram = unigram_dictionary.copy()
# for word in unigram_dictionary:
#    if word not in laender:
#        cleaned_unigram[word] = unigram_dictionary[word]

for word in laender:
    word = word.lower()
    for word1 in unigram_dictionary:
        word2 = word1.lower()
        if word1 in cleaned_unigram:
            if word2.startswith(word[:-1]):
                cleaned_unigram.pop(word1)

# cleaned_bigram = bigram_dictionary.copy()
# for word in laender:
#    word = word.lower()
#    for (a,b) in bigram_dictionary:
#        a1 = a.lower()
#        a2 = a.lower()
#        if (a,b) in cleaned_bigram:
#            if a1.startswith(word[:-1]) or a2.startswith(word[:-1]):
#                cleaned_bigram.pop((a,b))

filled_txts_with_dictionary("cleaned_unigram.txt", cleaned_unigram)
filled_txts_with_dictionary("cleaned_NE.txt", cleaned_NE)
# filled_txts("cleaner_bigram.txt", bigram_dictionary)
