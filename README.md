# German Video Game Ontology — NLP pipeline for domain vocabulary

Python pipeline that builds a German-language corpus about games and video games, extracts domain-specific terms (unigrams, bigrams and named entities) and prepares them for a multiple-inheritance ontology of *Spiel* and *Videospiel*.

Code from my bachelor's thesis *"Ontologieerstellung und Erfassung des fachspezifischen Vokabulars für Spiele mit Schwerpunkt Videospiele"* (B.Sc. Computational Linguistics, LMU Munich, 2022, grade 1.7). For this repository the scripts were grouped into numbered pipeline steps, their file paths aligned and a few bugs fixed (see [Changes since the thesis](#changes-since-the-thesis)).

## Results

- **Ontology with about 1,600 concepts**, each with a list of related terms (synonyms, acronyms, hyphenated spellings, inflected forms) and up to three superclasses (multiple inheritance).
- **Evaluation as a topic classifier:** 4.73 % of the unigrams of an unseen text about *World of Warcraft* matched the ontology, compared with 0.48 % for an unrelated news article about interest rates — and none of the news matches fell under the superclass *Videospiel*.
- **Domain vocabulary** in `data/`: 10,271 unigrams, 7,872 bigrams and 2,897 named entities with their corpus frequencies.

Example entry of the final ontology (ID, concept, related terms, superclass IDs):

```text
('165', 'Hot-Seat-Spiel', '(Hot-Seat-Spiele)', ['858', '163'])
('166', 'Koop-Spiel', '(Koop-Spiele, Koop-Spielen, Koop-Spiels)', ['124', '163'])
```

## Pipeline

| Step | Scripts | What happens |
| --- | --- | --- |
| 1. Corpus → frequency lists | `1_html_to_unigrams_ne_bigrams.py` | Crawled HTML (German Wikipedia, GameStar, game.de, videospielgeschichten.de) is cleaned with BeautifulSoup; named entities are extracted with spaCy (`de_core_news_sm`), unigrams and bigrams are counted without NLTK stop words |
| 2. Cleaning | `2_*.py` | Removes noise characters, tokens starting with digits, non-alphabetic bigrams, stop words, Wikipedia artefacts, months, countries and nationalities |
| 3. Letter case | `3_*.py` | Merges spelling variants that differ only in case (used only for a small part of the corpus, since different spellings are kept on purpose) |
| 4. Domain terms | `4_*.py` | Pulls out terms containing domain keywords (*spiel, game, konsole, video, computer, tech, simulat, …*) |
| 5. Manual review | `5_*.py` | Small interactive command-line tools to keep, toss or reclassify each term (unigram vs. named entity), with a progress bar |
| 6. Duplicates | `6_*.py` | Removes terms already classified from the remaining lists and merges dictionaries |
| 7. Variants and bigrams | `7_*.py` | Finds inflected forms of each term with regular expressions (e.g. *Abenteuerspiel → Abenteuerspiele, Abenteuerspielen*), groups terms by concept and keeps bigrams that contain a domain unigram |

The extracted terms were then organised into concepts, synonym lists and superclass relations in an SQLite database (DataGrip) — see chapter 5 of the thesis.

## Data

| File | Content |
| --- | --- |
| `data/spiel_unigram.txt` | Domain unigrams with frequencies |
| `data/spiel_bigram.txt` | Domain bigrams with frequencies |
| `data/NER_spiel.txt` | Domain named entities with frequencies |
| `data/cleaned_unigram.txt` | Remaining cleaned unigrams, not yet reviewed |
| `data/semantic_net/` | Examples of grouped terms (*Benachrichtigung*, genre hierarchy *Computerspielgenre*) |

Each `.txt` file holds a Python dictionary literal (`{term: frequency}`), read with `ast.literal_eval`. The crawled HTML pages are not included, as their content belongs to the respective websites.

## Running it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m spacy download de_core_news_sm
python -c "import nltk; nltk.download('stopwords')"

cd data                                  # scripts read and write files in the current folder
python ../pipeline/2_remove_stopwords.py
```

Notes:

- Most scripts **overwrite their input files**. Work on a copy of `data/`.
- Step 1 needs the crawled pages in `data/VideoSpieleData/` (crawled with [HTTrack](https://www.httrack.com/)).
- Some intermediate files (e.g. `cleaned_NE.txt`, `cleaned_bigram.txt`) are produced along the way and are not included.

## Changes since the thesis

While preparing this repository I reviewed the code and fixed these bugs. The results above come from the thesis, where many terms were also checked by hand.

- `3_choose_most_common_case.py`: the most frequent spelling was assigned as the whole list of variants instead of the single variant, and groups were merged more than once, which reset the summed frequencies.
- `4_extract_more_relevant_words.py`: named entities were compared with the keyword instead of the term, so every entity matched; domain unigrams were saved to the named-entity list instead of the unigram list.
- `4_extract_words_with_spiel.py`: unigrams were only matched against *spiel*, not against all keywords.
- `5_keep_or_toss_bigram.py`: the answer to the second prompt was ignored.
- `7_nachricht.py`: the frequency of a term was added to the list instead of the term itself.
- Minor: the old `try.py` was a duplicate of `6_delete_entries.py` and was removed; the file names `spiel_NE.txt` and `NER_spiel.txt` were unified; a regular expression now uses a raw string.

Each fix was tested on small sample data.

## Tech

Python · spaCy (German NER) · NLTK · BeautifulSoup · regular expressions · tqdm · SQLite / DataGrip · HTTrack
