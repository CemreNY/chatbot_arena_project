# What Makes a Chatbot Answer Win?
### Predicting Human Preference from Chatbot Arena Conversations

**Course:** MGT001376 — Digital Marketing & Text Analytics (TUM)
**Author:** Cemre Nur Gürbüz
**Marticulation Number:** 03812165
**Dataset:** lmsys/chatbot_arena_conversations (English only)
**Stack:** Python 3.11, single virtualenv, fixed random seed (42)

---

## Research question

Which textual features make AI-generated responses more likely to win in human preference comparisons?

This project pursues two goals:
(a) showcase creatively how different NLP methods can be used to extract meaningful textual features
(b) understand which textual characteristics make chatbot answers more likely to be preferred by human users.

---

## Notebooks (run in order)

| # | Notebook | Purpose | Assignment tasks |
|---|----------|---------|------------------|
| 00 | `00_setup.ipynb` | Environment check, HF auth, NLTK/spaCy | — |
| 01 | `01_load_clean.ipynb` | Load, English filter, reshape to long | — |
| 02 | `02_eda.ipynb` | Data exploration | 1–7 |
| 03 | `03_features_dict.ipynb` | Custom dictionaries | 8 |
| 04 | `04_features_lexicons.ipynb` | VADER, AFINN, NRC VAD | 9 |
| 05 | `05_features_politeness.ipynb` | Stanford-trained classifier + validation | 10 |
| 06 | `06_features_transformer.ipynb` | SiEBERT + emotion model | 11 |
| 07 | `07_features_extra.ipynb` | Readability, diversity, structure, similarity | 13 |
| 08 | `08_regression.ipynb` | Regression, non-linearity, Berger & Milkman | 14–16 |
| 09 | `09_findings_viz.ipynb` | SHAP, error analysis, implications | 17–18 |

Task 12 (fine-tuning a transformer) was optional and omitted for time; it is
documented as a limitation in the slide deck.

---

## Six NLP method families (Goal a)

1. Custom dictionaries (confidence, structure, empathy)
2. Off-the-shelf lexicons (VADER, AFINN, NRC VAD)
3. Trained ML classifier (TF-IDF + logistic regression on the Stanford Politeness Corpus)
4. Off-the-shelf transformers (SiEBERT, Hartmann emotion model)
5. Engineered features (readability, lexical diversity, structural, embedding similarity)
6. Topic modelling (LDA baseline + BERTopic)

---

## Headline findings (Goal b)

- Formatting wins: bulleted responses win 66% vs 49% (+17.8pp) — scannability beats tone.
- Winners are 54% longer (131 vs 85 words median), with diminishing returns past a point.
- Berger & Milkman (2012) partially transfers: anger (+) and sadness (−) match the arousal
  theory, but joy dominates — users reward positive competence, not arousal.
- Model identity matters most: adding model fixed effects raises pseudo-R² by 0.115,
  more than all text features combined (0.083). Vendor/model choice is the first-order
  marketing lever; copy and formatting are real but second-order.

---

## Reproducibility

- All paths resolved via `codes/utils/paths.py` (no absolute paths).
- Global seed = 42 set in every notebook via `codes/utils/seed.py`.
- Package versions pinned in `requirements.txt`.
- Raw data is immutable; notebooks read from `rawdata/`, write to `workingdata/` and `tempdata/`.

## How to run

1. Accept the gated dataset on Hugging Face, create a read token, `huggingface-cli login`.
2. Install dependencies `python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`
3. `python -m spacy download en_core_web_sm`
4. Run notebooks 00 → 09 in order.

For NRC VAD (Notebook 04), download `NRC-VAD-Lexicon.txt` from saifmohammad.com (https://saifmohammad.com/WebPages/nrc-vad.html) and place
it in `rawdata/`; the notebook falls back gracefully if it is absent.
