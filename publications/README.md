# From NCT numbers to PubMed papers

**34 more trials had a PubMed match when we searched titles and abstracts.** Of those,
29 had no PubMed ID in any reference in the trial record, even among background reading.

[Check your own NCT numbers on NewScience](https://newscience.ac/nct-to-pubmed?utm_source=github&utm_medium=notebook&utm_campaign=nct_pubmed)
or run these cells with Python 3. No account or API key is required. The dated file is separate from the announced
trial readouts in the parent directory.

This snapshot covers 332 completed industry-led interventional drug or biological trials with at least
one US location and an actual primary completion date in 2024. The registry phase includes Phase 3, so we retain
34 combined Phase 2/3 studies. Primary completion is when the last participant provided data
for the primary outcome. A study may have continued after that date.

ClinicalTrials.gov processed these records on 2026-12-22. NewScience checked them and Europe PMC on 2026-12-28.
The CSV contains identifiers, dates and link classifications. No abstracts are reproduced.

[Download the CSV](nct-pubmed-2026-12-28.csv) · [Read the notebook](nct-to-pubmed.ipynb) · [Run in Colab](https://colab.research.google.com/github/founden-bot/clinical-trial-readouts/blob/main/publications/nct-to-pubmed.ipynb)

We found links for **187 trials** through the registry and **221** after adding the
second search. The combined set contains 579 trial-paper pairs and 541 distinct papers.
Of the 111 trials with no match, 74 already had a results table on ClinicalTrials.gov.

## What did those 74 trials report?

**73 had a numeric group value for at least one primary outcome.** In [NCT04959032](https://newscience.ac/verify/NCT04959032?utm_source=github&utm_medium=notebook&utm_campaign=registry_outcomes), the registry gave no median time to relapse for either group and still reported a comparison. The [notebook](trial-outcomes.ipynb) shows how to identify that exception. A missing PubMed match does not establish that a study went unpublished.

[Download the Excel counts](trial-outcome-counts-2026-12-29.xlsx) · [Download the CSV](trial-outcome-counts-2026-12-29.csv) · [Review the search](https://newscience.ac/nct-to-pubmed?utm_source=github&utm_medium=notebook&utm_campaign=registry_outcomes#study)

ClinicalTrials.gov processed the outcome data on 2026-12-28. NewScience retrieved them on 2026-12-29. The counts cover 840 outcome tables and 6,535 measurement cells, including 42 marked NA. Cells can describe the same participants more than once. The dated counts are available under CC BY 4.0.

## Check one paper

[Download inspect_paper.py](inspect_paper.py) and run it with one public PubMed ID or DOI.
It uses only the Python 3 standard library. It sends the identifier to NewScience. No sign-in or API key is needed.

```sh
python3 inspect_paper.py 33567185
python3 inspect_paper.py 10.1056/NEJMoa2032183 > paper.json
```

These two identifiers describe the same paper. Look for NCT03548935 and check where PubMed records the number.
The script asks the [trial publications connector](https://newscience.ac/nct-to-pubmed?utm_source=github&utm_medium=repo&utm_campaign=paper_evidence) which tools it offers. The first field of the JSON tells you which check ran.

* `inspect_paper_evidence` checks up to five trial numbers for a reciprocal reference by PMID. It returns the first primary outcome table when it fits, with groups and denominators intact. Follow `results_and_excel` for all posted tables. The separate `citations` section counts citing papers in Europe PMC by first publication date over 90 days. Open `review_and_follow` to see the list and choose whether to get updates.
* `find_trials_for_publications` returns trial matches and registry posting dates on servers that only offer this lookup. Open `page` to review the matches.

A trial number in a paper may refer to another study. A registry table describes what was posted there, which may differ from the authors’ analysis. A citation can dispute the paper. A missing count means the source could not be checked. Never count that as zero.

## Starting with PubMed IDs or DOIs?

[Check a reference list on NewScience](https://newscience.ac/pubmed-to-nct?utm_source=github&utm_medium=repo&utm_campaign=pubmed_nct) · [Download field flags](pubmed-nct-fields-2026-12-28.csv) · [Read the notebook](pubmed-to-nct.ipynb) · [Run in Colab](https://colab.research.google.com/github/founden-bot/clinical-trial-readouts/blob/main/publications/pubmed-to-nct.ipynb)

On 2026-12-28 we looked for each trial number in the linked PubMed record. Of 579 pairs,
526 had the number in the title or abstract and **44 more** had it only in the
secondary identifier field. The other 9 were marked as results in ClinicalTrials.gov.
The comparison covers only the pairs in this sample. Of the 221 linked trials,
118 had multiple papers, so check for overlapping participants before adding counts.

## Rebuild both sets of links

One row represents an NCT and a PubMed ID. A blank PMID keeps trials with no candidate in the denominator.
ClinicalTrials.gov references labelled RESULT (entered as a result) or DERIVED (linked automatically) make up
the registry set. BACKGROUND rows are retained for inspection but make no contribution on their own.
The second set counts exact NCT numbers in titles or abstracts of PubMed records indexed by Europe PMC.
The same PMID can name several trials. Count each pair once, then count distinct trials and distinct papers
separately. A results table on the registry is measured independently.

A paper can be a protocol, a review or a later analysis. Read it to see which question it answers.
Missing matches cannot establish that a trial went unpublished. The figures describe this cohort only.

### Source queries

[ClinicalTrials.gov](https://clinicaltrials.gov/) API v2 studies query.term

`AREA[StudyType]INTERVENTIONAL AND AREA[Phase]PHASE3 AND AREA[LeadSponsorClass]INDUSTRY AND AREA[OverallStatus]COMPLETED AND AREA[PrimaryCompletionDate]RANGE[2024-01-01,2024-12-31] AND (AREA[InterventionType]DRUG OR AREA[InterventionType]BIOLOGICAL) AND AREA[LocationCountry]"United States"`

[Europe PMC](https://europepmc.org/RestfulWebService) REST search, for example
`SRC:MED AND TITLE_ABS:"NCT04820309"`. We matched exact identifiers within a batch, then compared the
distinct PubMed IDs against separate title and abstract queries. New records or corrections can change
a fresh search. This notebook counts the frozen CSV so the original result remains reproducible.

NewScience, *From NCT numbers to PubMed papers*, 2026-12-28. The original compilation and
analysis are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Source records
remain subject to [ClinicalTrials.gov terms](https://clinicaltrials.gov/about-site/terms-conditions) and
[Europe PMC terms](https://europepmc.org/Copyright). Cite the source services and date when reusing the file.
