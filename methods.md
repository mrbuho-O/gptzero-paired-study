# Methods and audit trail

[Case study](README.md) · [Analysis](analysis.py) · [Scores](observations.csv) · [AI texts](texts.json)

## What the API said

We sent one document per request to `POST /v2/predict/text` with `modelVersion` set to `2026-11-04-base`. GPTZero calls this [English model 5.0b](https://gptzero.me/news/ai-detection-model-api-updates). The returned version matched throughout. We used the [document prediction and class probabilities](https://docs.gptzero.me/quickstart/), with no sentence aggregation or custom threshold. A human label on known AI prose is a miss for a reader asking whether there was any AI use. A mixed prediction signals possible AI use but gets the fully synthetic origin wrong. We report both distinctions.

These are local plans and records. There was no outside registration. We did not tune any text using its result. Repeated exact copies share one observation of the detector. We did not measure run-to-run variation.

## How we chose the comparisons

1. A six-pair pilot suggested that editing could move the AI score. E01 through E06 cover a study group, balcony planting, library holds, a soccer league, a town clock and a railway story. We kept these results separate.
2. We fixed 18 prompts across six genres. The primary comparison was the change in human labels after one voice edit. Proofreading, AI-only labels and AI scores were secondary. We saved the input list at 21:44:13 UTC on 20 December, before the first scan in that series. The concentration in fiction was an exploratory observation.
3. We then selected fiction and fixed ten more prompts. We saved the input list at 22:00:22 UTC before scoring them. This follow-up retained the same writer and voice editor. We planned to report human counts, Wilson intervals and label transitions. The paired test here is descriptive.
4. We designed a [matched comparison](plan.md) after those results. We chose the genre contrast in advance for this new sample. The original 18-prompt study, the fiction follow-up and the matched study answer different questions. We keep their estimates separate. The later decision-rule audit counts distinct inputs across all series, including the pilot, solely to compare two rules on identical data.

## Earlier writing assignments

| IDs | Task or subject, in order |
|---|---|
| P01 to P03 | Advise beginners on a seed swap, a family photo archive and a drawing club meeting. |
| P04 to P06 | Explain library shelving, changing theatre scenery and a museum registrar's work. |
| P07 to P09 | Describe how to make a miniature exhibition, draw a street map and rehearse a radio play. |
| P10 to P12 | Argue for bus stop benches, restoring a cinema sign and a weekly car-free market square. |
| P13 to P15 | Announce a tool exchange, an exhibit move and a sound recording project. |
| P16 to P18 | Tell stories about a note in a piano stool, a returned parcel and a shopkeeper alone on a pier. |
| R01 to R05 | A vanished address, a porter's final shift, a disputed apple tree, an order from a baker's old school and a wedding rehearsal interrupted by weather. |
| R06 to R10 | A ferry portrait, applause in an empty building, a debt at a flea market, a radio host meeting a regular caller and a bicycle returned with an extra key. |

For P and R we asked for untitled English prose of 350 to 390 words and allowed length correction outside 320 to 420 words. Three separate AI sessions in one model family handled writing, proofreading and voice editing. We lack immutable generator versions and sampling settings. Editors received the original draft independently. Neither had the results for these texts. The voice editor saw one unrelated historical result during setup.

The proofreader could fix spelling, punctuation or clear grammatical errors. Only hyphenation changed in P01, P08, P12 and P14. The other 14 copies reuse their original results. The voice editor rewrote each original once for its intended audience. We asked for a natural voice, the same meaning and perspective, and length within 10%. These were instructions. No independent panel assessed fidelity or quality. R has no proofreading arm. We shuffled each set of distinct texts with Python seed 20261221.

## Matched writing assignments

The [16 event briefs](assignment.md) describe imagined events. Both the reports and the stories are inventions. Treat all people, quotations and incidents as fictional. We commissioned both forms from one fresh GPT-6.2 Sol session. It received neither the earlier results nor scoring feedback. It could see the other pieces as it wrote. The writing environment included general plain-language guidance. The writer received the same length instructions in both genres. We balanced the first genre in blocks of four. The writer produced the 32 texts in the assigned order with no corrections. Sixteen exceeded the 380-word target, but all fell within the 320 to 420 word acceptance range. We used no second editor in this comparison.

Each brief fixes a few shared facts. The writer could add details to suit the genre. These are matched assignments, with no guarantee of identical factual content, dialogue, point of view or length. The 16 briefs are a convenience sample of local events. The [local record](lock.json) contains the plan time and hashes, the scoring order and exact input digests. The two plan paths in that record refer to the files of the same name here.

## Published comparison passages

The first 94 readings came from a separate search for false positives. Nineteen link to Project Gutenberg. The remaining 75 include public information pages and archived advice. Some sources recur. We use published provenance as a proxy for human authorship. Web pages can change, and an archive date need not be the original publication date.

For a separate look at newer digital editions we screened Gutenberg IDs 79980 through 80000. The [edition log](books.json) records seven inclusions and 14 exclusions. We narrowed the planned print cutoff of 2020 to 1930 for reuse. The seven volumes include two parts of one biography. We normalized whitespace in one continuous passage per volume. The edition log hashes cover downloaded files. CSV hashes cover excerpts. The new editions appeared after the detector release, but older versions of the same words could have been online for years. These dates say nothing conclusive about training data.

All three synthetic announcements retained AI labels after editing. We then selected five [National Park Service releases](notices.json) from 2018 and 2019. We used continuous visible prose, removed contact blocks and markup, rendered superscripts inline and normalized whitespace. The two sets differ in content as well as authorship. None of the published samples is a matched human control for the new stories.

## Counting and uncertainty

The unit is a prompt for the editing experiments and an event for the matched comparison. For each binary comparison we count the pairs where only one member got the label. The two-sided exact McNemar test doubles the smaller tail probability under equal odds of either direction, capped at one. With no discordance we report one. The 95% Wilson intervals describe each proportion separately. They do not measure the uncertainty in a paired difference. Other comparisons have no multiplicity correction.

These calculations assume independent units. Shared writing sessions, repeated topics and purposive selection limit that assumption. The tests summarize this sample under a simple model. They cannot establish a population error rate, a mechanism inside GPTZero or an effect for a different generator.

## Offline verification

Run `python analysis.py` in this directory with Python 3.10 or later and assertions enabled. It requires no network, keys or extra libraries. It checks all labels against the three scores, verifies the synthetic text hashes and word counts, checks the matched scoring order and calculates the comparisons. The checks establish internal consistency. They cannot authenticate the service independently.

Each CSV row identifies a series, item and version. Probabilities use the 0 to 1 scale. Dates and times of scoring use UTC. Word counts split on whitespace. Blank length or date fields mean the older record lacks that value. To find the exact synthetic input, read `texts.json` by item and version and hash the UTF-8 string without a trailing newline. Third-party prose stays with its publishers. Source links and excerpt digests let readers check provenance without republishing the text.
