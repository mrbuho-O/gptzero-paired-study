# How a 50% AI score cutoff loses 17 GPTZero warnings

**mrbuho-O** · 20 December 2026 UTC · [Methods](methods.md) · [Data](observations.csv) · [Reproduce the results](analysis.py)

GPTZero gave an AI-written story about a returned parcel an AI score of **0.09%**. It gave the same story a mixed score of **99.91%**. Someone who kept only the AI column would throw away the strongest signal in the result.

We found 17 such disagreements in 104 distinct, fully AI-written texts when we compared two ways to answer one question. Does the detector signal any AI use?

| Review rule | Signals | Misses |
|---|---:|---:|
| Count GPTZero's AI and mixed labels | 90 | 14 |
| Require an AI class score of at least 50% | 73 | 31 |

The second rule is a hypothetical shortcut we chose for this audit. GPTZero [returns three class scores and a predicted class](https://docs.gptzero.me/quickstart/). We tried the shortcut after seeing the data. Here it kept every AI label and discarded all 17 mixed labels. Five of those mixed predictions had AI scores below 1%. A mixed label still understates the authorship in this experiment. Every passage in the table came entirely from AI.

The counts describe a collection of related drafts and edits. The 14 human predictions include both versions of three stories. They are useful for auditing how a decision rule handles the same documents. They cannot estimate how often GPTZero misses AI writing in the wild.

## Does fiction account for the misses?

We first noticed a cluster of human labels in edited fiction. In a follow-up on ten stories, three already had that label before editing. To separate the writing assignment from the subject matter, we gave a fresh AI writer [16 invented events](assignment.md). For each event it wrote a local news report and a short story. It had no access to the earlier results. We tested the first drafts without an editor.

One event was a rowing race in borrowed boats. A loose seat delayed the start by fifteen minutes. The youngest crew came second. GPTZero gave the report a 100% AI score. It labeled the story human with an 80.67% human score. **That was the only human label in all 32 new drafts.**

![Each row pairs a local report with a short story. The rowing story was the only human prediction. Four other texts received mixed predictions.](events.svg)

| Report label | Story labeled AI | Story labeled mixed | Story labeled human |
|---|---:|---:|---:|
| AI | 11 | 3 | 1 |
| Mixed | 1 | 0 | 0 |
| Human | 0 | 0 | 0 |

Our [planned comparison](plan.md) found a gap of 6.25 percentage points in human labels. Only one pair differed on human status. That gives a two-sided exact McNemar *p* of 1.00. The 95% Wilson intervals span 1.1% to 28.3% for stories and 0% to 19.4% for reports. The human score tied at zero in 15 pairs and rose in one, for a median difference of zero. This sample gives little evidence for a general fiction effect. It also leaves room for a meaningful difference.

Stories averaged 388.5 words and reports 373.1. All 16 pairs met our 10% length comparison rule. The writer tackled the story first for eight events and the report first for eight. All eight stories written first received AI labels. Of the eight written second, four received AI labels, three mixed and one human. The one mixed report also came second. We planned the order breakdown. The pattern across both genres caught our attention afterward. Writing order followed a fixed schedule, so topic or chance could explain it. We shuffled the scan order separately.

## Why we tested the first draft

An exploratory pilot made editing look powerful. After a second AI rewrote six AI drafts, the median AI score dropped from 94.4% to 3.1%. Yet GPTZero called only one edit human. Four came back mixed.

We tried again with 18 new prompts, three each for advice, explanations, procedures, opinion, announcements and fiction. The writer and editors had no results for these passages. We chose the human label as the main outcome before scanning.

| In the 18-prompt test | AI | Mixed | Human |
|---|---:|---:|---:|
| Original | 16 | 2 | 0 |
| Proofread | 16 | 2 | 0 |
| Rewritten for voice | 10 | 6 | 2 |

Four AI labels became mixed and two became human. The other 12 labels held. The edited human fraction was 11.1% with a 95% Wilson interval of 3.1% to 32.8%. Only two pairs changed human status, giving a two-sided exact McNemar *p* of 0.50. Proofreading changed just four texts, all in hyphenation, and no scores.

Both human labels went to stories. That was a clue we noticed after seeing the results. We chose ten new story prompts and kept the same AI writer and editor. GPTZero called seven edited stories human. **Three of those seven already had a human label on the first draft.**

| What happened to the ten stories | Count |
|---|---:|
| Human stayed human | 3 |
| AI became human | 4 |
| AI stayed AI | 3 |
| Human became AI | 0 |

That leaves four new misses, with none in the opposite direction. The paired *p* was 0.125. The human fraction rose from 30% to 70%, with wide 95% Wilson intervals of 10.8% to 60.3% and 39.7% to 89.2%. We could see the changes on these texts. We could not estimate a general editing effect with much precision.

## What a single score hides

Three fully AI-written stories illustrate why a benchmark needs the [whole API prediction](https://docs.gptzero.me/quickstart/). The columns give the detector's scores for competing document classes. They do not measure how many words came from AI.

| Edited story | AI | Mixed | Human | Returned label |
|---|---:|---:|---:|---|
| P17, returned parcel | 0.09% | 99.91% | 0% | Mixed |
| P18, last on the pier | 35.46% | 0% | 64.54% | Human |
| R03, apple tree | 41.11% | 9.14% | 49.75% | Human |

The lowest AI score here belongs to the only story that still drew an AI signal. In the apple tree story, human won with less than half the score. A rule that treats every AI score below 50% as human loses the distinction between the first two stories. A rule that requires a human score above 50% misses the third prediction.

## What happened on published writing

GPTZero labeled all 106 published passages human. They include 94 earlier selections, seven passages from newer Project Gutenberg editions and five historical National Park Service announcements. The highest AI score was 1.515%. The convenience sample cannot test very rare false positives or tell us how GPTZero treats human stories matched to these prompts. None of the synthetic texts provides evidence of a human false positive.

## A check for anyone building a benchmark

The [RAID benchmark](https://aclanthology.org/2024.acl-long.674/) tests detectors across domains and generators. Our smaller experiment pairs assignments within an event and keeps each edit beside its original. That makes two counting errors easy to spot.

First, decide whether the task is to detect any AI involvement or to identify a fully AI-written document. Save all three scores with the returned label. A benchmark can report both outcomes side by side. In our 32 new drafts the counts are 31 and 27. Second, publish a transition table whenever an editor is involved. Counting seven misses after editing as seven changes would have credited the editor with three misses that were already there.

A stronger follow-up would assign the two versions of an event to isolated sessions, randomize writing order and repeat the design across generators. It would also include human writers working from the same briefs. Without that comparison, these results cannot tell an editor whether to trust a judgment about any particular writer.

## Check the evidence

GPTZero supplied the API credits through its [research challenge](https://gptzero.me/bounty). We used English model [5.0b](https://gptzero.me/news/ai-detection-model-api-updates) throughout. The data cover 210 distinct inputs. Fourteen unchanged proof copies bring the table to 224 rows.

Download the repository and run `python analysis.py` with Python 3.10 or later. The [script](analysis.py) works offline. It checks the [original AI texts](texts.json) against the [scores and source links](observations.csv) and reproduces the comparisons. The [methods](methods.md) explain the sample choices, uncertainty and limits of the records.
