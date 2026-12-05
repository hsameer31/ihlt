# IHLT Project: Semantic Textual Similarity (SemEval 2012, Task 6)

Master in Artificial Intelligence (MAI), course *Introduction to Human Language Technologies*.

Given two sentences, predict how similar their meaning is on a 0–5 scale. Systems are evaluated with the Pearson correlation against human scores, exactly as in the official SemEval 2012 task.

## Open in Colab

Open the notebook directly in Colab:

`https://colab.research.google.com/github/hsameer31/ihlt/blob/main/sts-SamirHamada-ShayaArya.ipynb`

The notebook already contains every output, so it can be read without running it. A full run takes about 7–10 minutes. The first cells download the NLTK data, the spaCy model and the task data from the [course repository](https://github.com/smedina-upc/ihlt).

## Run locally

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
jupyter notebook sts-SamirHamada-ShayaArya.ipynb
```

## Approaches

| Approach | Features | Pearson (ALL) | Rank of 90 (89 official runs plus ours) |
|---|---|---|---|
| Lexical | word, lemma, n-gram and character overlap; numbers; named entities; WordNet alignment | 0.756 | 11th |
| Syntactic only | PoS-tag n-grams, dependency labels and structure (no words) | 0.367 | 83rd |
| Lexical + syntactic | everything above plus lexicalised dependency triples | 0.768 | 9th |
| **Final: domain-specific** | same features, one Random Forest per known domain | **0.797** | **5th** |

Official baseline: 0.311. Threshold for full marks on results (10th participant): 0.7562.

## Project rules (from the statement)

- Use only the SemEval 2012 Task 6 data.
- No pre-trained word or sentence embeddings (BERT, word2vec, etc.). spaCy is used only for tokens, lemmas, PoS, dependencies and NER, never its vectors.
- Explore the lexical dimension, the syntactic dimension alone, and their combination. Compare the results with each other and with the official results.
- Deliverables on el Racó: `sts-SamirHamada-ShayaArya.ipynb` and `sts-SamirHamada-ShayaArya.pdf` (slides).

## Grading

`0.1 code effectiveness + 0.05 readability + 0.05 NLP libraries + 0.4 analysis of results + 0.2 results + 0.2 oral presentation`

## Authors

Samir Hamada, Shaya Arya
