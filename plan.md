# Matched comparison plan

20 December 2026 UTC. Local plan, written during text production and before scoring. The earlier experiments suggested a concentration of human labels in fiction. They used different topics for different genres.

Does GPTZero 5.0b give more human labels to AI short stories than to AI local news reports on the same invented events? Compare first drafts only. This asks whether the pattern can occur without an editor. It does not retest the causal effect of editing.

Use the 16 fixed [briefs](assignment.md). One fresh AI writing session will produce both versions of each event without the prior results or any detector feedback. Balance requested writing order across events. Allow only the specified length corrections. Keep every pair. Record deviations. Freeze UTF-8 input hashes and check for duplicates before scoring. Use shuffled order with Python seed 20261220. Request English model 2026-11-04-base once per new text.

The unit is the event. The primary outcome is the difference in the proportion of human labels, story minus report. Treat either AI or mixed as an AI signal. Show the full paired table. Use a two-sided exact McNemar test at 0.05 on discordant pairs, with separate 95% Wilson intervals for the two proportions. These are descriptive aids under an independence assumption. One writer and a fixed set of briefs limit inference.

Secondary checks will show word counts, results by requested writing order, AI-only labels and paired differences in the human score. Count positive, negative and tied score differences. Show the median within-pair change in percentage points. Check the label gap among pairs whose lengths differ by at most 10% of the report length. Do not select additional texts after seeing results.
