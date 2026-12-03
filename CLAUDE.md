# CLAUDE.md: context for Claude Code

## What this repo is
University project for IHLT (MAI master, UPC). Task: **Semantic Textual Similarity**, SemEval 2012 Task 6. Predict a 0–5 similarity score for sentence pairs; the metric is Pearson correlation with the gold scores.

Official statement: https://smedina-upc.github.io/ihlt/sts/index.html
Course lab repo (data and session materials): https://github.com/smedina-upc/ihlt (branch `master`, data in `sts/resources/*.tgz`)

## Hard rules from the statement (do not break)
- Only the task data may be used (train, test-gold, task6-submissions). No external corpora.
- **No pre-trained word or sentence embeddings** (BERT, word2vec, GloVe, spaCy vectors, sentence-transformers). spaCy `en_core_web_sm` is used only for tokenisation, lemmas, PoS, dependencies and NER.
- The project must cover: (1) lexical dimension, (2) syntactic dimension **alone** (structure only, no words), (3) the combination, and (4) a comparison among our approaches and against the official results.
- Deliverables: `sts-SamirHamada-ShayaArya.ipynb` and `sts-SamirHamada-ShayaArya.pdf` (slides), uploaded to el Racó before the oral presentation. Due 10 Dec 2026; presentations 10 and 17 Dec.

## Grading
`0.1 code effectiveness + 0.05 readability/efficiency + 0.05 NLP libraries + 0.4 analysis & representation of results + 0.2 results + 0.2 oral presentation`
Results: 10 if Pearson ALL > 0.7562 (10th participant), 0 if below baseline 0.311, proportional in between. We are already above the threshold, so **prioritise analysis quality over a higher score**.

## Notebook structure (`sts-SamirHamada-ShayaArya.ipynb`)
1. Setup: imports; NLTK data and the spaCy model are downloaded if missing.
2. Data: downloads and extracts the task archives into the working dir if missing. Train = MSRpar, MSRvid, SMTeuroparl. Test = those three plus surprise.OnWN and surprise.SMTnews.
3. Pre-processing: every unique sentence is parsed once with spaCy into the `docs` dict (sentence → Doc).
4. Set measures: jaccard, dice, overlap, cosine; `set_measures(prefix, a, b)` returns all four.
5. Lexical features (`lex_` prefix): words, content words, lemmas, word bigrams, char 2/3/4-grams, numbers, NER, length, WordNet alignment (path / wup / lin, Mihalcea-style, top 3 senses).
6. Syntactic features (`syn_`, structure only): PoS 1/2/3-grams, Penn-tag bigrams, dependency labels, (dep, head PoS, child PoS) triples, root PoS, tree depth, PoS proportions. Lexicalised syntax (`lsy_`): (head lemma, dep, child lemma) triples, subject/object lemmas, root lemma.
7. Evaluation: `evaluate(pred)` returns per-dataset Pearson plus **ALL** (pooled, the official ranking metric) and **Mean** (size-weighted). `MODELS` = RandomForest, GradBoost, SVR. `fit_predict(cols, model, tr, te)`.
8. Unsupervised single-measure baselines.
9. Supervised models per feature group: Lexical, Syntactic, Lex+Syn, Lex+Syn+LexSyn.
10. Extra component: `domain_system` trains one model per known training domain; the global model handles the surprise sets. Final system = domain-specific Random Forest.
11. Official comparison: recomputes Pearson for every run in `task6-submissions` (skips random/constant baselines). `rank(score)` gives our position.
12. Analysis: per-dataset chart, ablation by feature family, RF feature importance, error analysis (gold bins, scatter plots, worst over- and under-estimations).
13. Summary table of all systems.
14. Conclusions: a **draft**; the students must rewrite it in their own words.

## Current results (deterministic, random_state=0)
| System | ALL | Mean | Rank (ALL, of 87) |
|---|---|---|---|
| Lexical RF | 0.7556 | 0.6746 | 10 |
| Syntactic RF | 0.3675 | 0.2647 | 81 |
| Lex+Syn+LexSyn RF | 0.7684 | 0.6807 | 8 |
| Domain-specific RF (final) | 0.7973 | 0.6794 | 5 |

Key findings: WordNet alignment is the most valuable family in the ablation (−0.023 ALL when removed); char bigrams are the best single measure on MSRpar, SMTeuroparl and OnWN; syntax alone is weak (near 0 on MSRvid and SMTeuroparl); domain-specific models mainly improve ALL by calibrating score scales across datasets.

## Conventions
- Feature column prefixes: `lex_`, `syn_`, `lsy_`. Group lists: `LEX`, `SYN`, `LSY`, `ALLC`.
- Every system's scores go into the `results` dict as `{"<group> / <model>": evaluate(pred)}`.
- Predictions are clipped to [0, 5].
- Feature extraction takes about 3 minutes (mostly WordNet); a full run takes about 7–10 minutes.
- Keep the notebook self-contained and runnable top to bottom in Colab.

## Still to do
- Authors: Samir Hamada and Shaya Arya (file naming matches their lab submissions: `ex<N>-SamirHamada-ShayaArya.ipynb`).
- Rewrite the conclusions (section 14) in the students' own words.
- Slides (PDF, about 8–10): task, approaches, results vs official, analysis, conclusions.
- Optional small experiments for the analysis (stopwords on/off, WordNet 1 vs 3 senses, a concrete example of why syntax alone fails).
