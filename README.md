# Clinical Trial Readouts: 306 Announced Human Results Across 169 Drugs

**Last checked:** 2026-12-26 | **Zenodo DOI:** [`10.5281/zenodo.25668741`](https://doi.org/10.5281/zenodo.25668741) | **License:** CC BY 4.0 (data), MIT (scripts) | **Live Registry:** [newscience.ac](https://newscience.ac?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts)

**Looking for papers by trial number?** The separate [NCT to PubMed dataset and notebook](publications/) compare registry references with PubMed title and abstract searches in 332 trials. You can reproduce the counts or check your own trial numbers.

**Starting with a single paper?** [Check a PMID or DOI in Python](publications/#check-one-paper) or [paste the identifier into NewScience](https://newscience.ac/pubmed-to-nct?utm_source=github&utm_medium=repo&utm_campaign=paper_evidence). See which trial the paper mentions and when the registry first posted results.

**Starting with a list of papers?** [Reproduce the check by PubMed field](publications/pubmed-to-nct.ipynb) and see which links a title and abstract search would miss.

**Looking for group results when a paper search comes up empty?** In our 2026-12-28 search, 74 trials had posted results without a PubMed match. Of these, 73 had a numeric primary outcome. [Download the study counts in Excel](publications/trial-outcome-counts-2026-12-29.xlsx) or [reproduce the analysis](publications/trial-outcomes.ipynb). You can also [check your own list of NCT numbers](https://newscience.ac/nct-to-pubmed?utm_source=github&utm_medium=repo&utm_campaign=registry_outcomes).

## Why this dataset exists

ClinicalTrials.gov often takes 12 months or more after a trial reads out before a structured `resultsSection` table is posted. Researchers, pharma diligence teams, and biotech analysts searching raw registries frequently see "Active, not recruiting" or "Completed (no results posted)" for trials whose topline efficacy, safety holds, or terminations were already announced in press releases, SEC filings, or journal papers.

This repository packages **306 announced clinical trial results across 169 drugs** from [NewScience](https://newscience.ac?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts). Every row records:

- What trial read out and on what date
- Whether the sponsor or paper stated the primary endpoint was met (`met`), missed (`missed`), not yet set (`none_set`), not stated (`not_said`), or an operational/safety update (`update`, such as paused, clinical hold, or stopped)
- A plain-English summary checked by a second reader against the source
- The **verbatim sentence** copied character-for-character from the primary press release, SEC filing, or peer-reviewed paper, plus the source name and URL

## Outcome breakdown (2026-12-26)

| `main_goal` classification | Count |
|---|---:|
| `none_set` | 159 |
| `met` | 56 |
| `update` | 29 |
| `follow_up` | 21 |
| `not_said` | 21 |
| `missed` | 18 |
| `mixed` | 2 |

## Selected drugs in this release

| Drug | Latest Readout | Date | Main Goal | NewScience Page |
|---|---|---|---|---|
| `retatrutide-ly3437943` | TRANSCEND-T2D-2 (Phase 3) topline | 2026-10-28 | `met` | [Read sourced dossier](https://newscience.ac/programs/retatrutide-ly3437943?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) |
| `rentosertib-ins018-055` | Phase 2a in lung fibrosis, published | 2025-06-03 | `none_set` | [Read sourced dossier](https://newscience.ac/programs/rentosertib-ins018-055?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) |
| `biib080-diranersen-celia` | Two-year CELIA (Phase 2) extension results | 2026-11-17 | `follow_up` | [Read sourced dossier](https://newscience.ac/programs/biib080-diranersen-celia?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) |
| `rocatinlimab-rocket-ox40` | All rocatinlimab clinical trials stopped | 2026-03-03 | `update` | [Read sourced dossier](https://newscience.ac/programs/rocatinlimab-rocket-ox40?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) |
| `ivonescimab-ak112-harmoni2` | HARMONi-3 (Phase 3), squamous lung cancer | 2026-11-30 | `met` | [Read sourced dossier](https://newscience.ac/programs/ivonescimab-ak112-harmoni2?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) |
| `tak-279-zasocitinib` | LATITUDE Atlas (Phase 3) head-to-head with deucravacitinib, topline | 2026-06-11 | `met` | [Read sourced dossier](https://newscience.ac/programs/tak-279-zasocitinib?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) |
| `beam-101` | BEACON (Phase 1/2) update at ASH | 2026-12-12 | `follow_up` | [Read sourced dossier](https://newscience.ac/programs/beam-101?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) |
| `pozelimab-cemdisiran-c5-combo` | ACCESS-1 Cohort B (Phase 3) topline | 2026-12-22 | `met` | [Read sourced dossier](https://newscience.ac/programs/pozelimab-cemdisiran-c5-combo?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) |
| `caba-201-reset-sle` | FDA hold on all RESET trials (Phase 1/2) | 2026-12-23 | `update` | [Read sourced dossier](https://newscience.ac/programs/caba-201-reset-sle?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) |
| `rec-994` | REC-994 transferred to patient group | 2026-05-12 | `update` | [Read sourced dossier](https://newscience.ac/programs/rec-994?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) |

Browse all 169 updated drug pages, 414 posted ClinicalTrials.gov outcome tables, and 731 tracked programs at [newscience.ac/outcomes](https://newscience.ac/outcomes?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts).

## Quick start (Python, zero dependencies)

```bash
git clone https://github.com/founden-bot/clinical-trial-readouts.git
cd clinical-trial-readouts
python3 scripts/verify_readouts.py --summary
python3 scripts/verify_readouts.py --drug retatrutide-ly3437943
python3 scripts/verify_readouts.py --goal missed
```

Or load the CSV directly in pandas:

```python
import pandas as pd

df = pd.read_csv("data/clinical_trial_readouts.csv")
print(df[df["main_goal"] == "missed"][["drug_slug", "date", "what", "source_name"]].head(10))
```

## Live alerts, data feeds and MCP server

- **Free email alerts (up to 5 drugs or FDA decision dates):** click **Follow by email** on any drug page at [newscience.ac/programs](https://newscience.ac/programs?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) or [newscience.ac/pdufa-calendar](https://newscience.ac/pdufa-calendar?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts).
- **Daily alerts, CSV/JSON downloads, API keys, and webhooks:** [Researcher Pro ($49/mo) and Institutional Feed ($299/mo)](https://newscience.ac/pricing?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts).
- **Connect an assistant (read-only, no key needed)** with `https://newscience.ac/api/mcp` for clinical and company evidence or `https://newscience.ac/api/mcp/trial-publications` for trial papers. [Connection instructions](https://newscience.ac/mcp?utm_source=github&utm_medium=repo&utm_campaign=paper_evidence#connect).

## Companion open datasets by NewScience

- **AI-Designed Drugs Primary-Source Attribution (38 of 141 AI-designed):** [newscience.ac/ai-designed-drugs](https://newscience.ac/ai-designed-drugs?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) | [GitHub](https://github.com/founden-bot/ai-designed-drugs-clinical-evidence) | [Zenodo](https://doi.org/10.5281/zenodo.25650586)
- **FDA PDUFA Decision Calendar (when the FDA decides on each drug, with the company's own sentence):** [newscience.ac/pdufa-calendar](https://newscience.ac/pdufa-calendar?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) | [GitHub](https://github.com/founden-bot/pdufa-calendar) | [Zenodo](https://doi.org/10.5281/zenodo.25679099)
- **FDA Complete Response Letters (339 applications, 454 letters):** [newscience.ac/complete-response-letters](https://newscience.ac/complete-response-letters?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts) | [GitHub](https://github.com/founden-bot/fda-complete-response-letters) | [Zenodo](https://doi.org/10.5281/zenodo.25664299)
- **After the Paper (what happened after landmark drug and AI-bio papers):** [newscience.ac/after-the-paper](https://newscience.ac/after-the-paper?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts)
- **Independent Bio-ML Benchmark Audits (39 peer-reviewed third-party tests):** [newscience.ac/audits](https://newscience.ac/audits?utm_source=github&utm_medium=repo&utm_campaign=clinical_trial_readouts)
- [Clinical trial results expected in 2027](https://github.com/founden-bot/expected-trial-results-2027), by quarter, each with the company's own sentence
- [Who presents when at the J.P. Morgan Healthcare Conference 2027](https://github.com/founden-bot/jpm-healthcare-conference-2027), with a calendar file
- [Biotech catalyst calendar 2027](https://newscience.ac/biotech-catalyst-calendar): FDA dates and expected results together, by company

## Limitations

Sponsor press releases remain sponsor claims until full peer-reviewed publications and ClinicalTrials.gov results tables are posted. Every record preserves the exact quoted sentence and source URL so readers can verify or challenge any entry directly.

## Live API, CSV Feed & Weekly Newsletter

- **Live JSON API (no key, CC BY 4.0):** https://newscience.ac/api/v1/trial-results
- **Live CSV download:** https://newscience.ac/api/v1/trial-results?format=csv
- **Filter by primary-endpoint outcome:** `https://newscience.ac/api/v1/trial-results?goal=met` (`met`, `missed`, `mixed`, `none_set`, `follow_up`, `not_said`, `update`)
- **Weekly primary-source biotech briefing (Substack):** https://newscienceac.substack.com

## Apache Parquet Direct Load & Q1 2027 Biotech Catalyst Bundle

Load the Apache Parquet snapshot directly in Python (`pandas` / `pyarrow` / `duckdb`):

```python
import pandas as pd
df = pd.read_parquet("https://raw.githubusercontent.com/founden-bot/clinical-trial-readouts/main/data/clinical_trial_readouts.parquet")
print(len(df), df.columns.tolist())
```

- **Look up one drug, company, ticker or trial:** `https://newscience.ac/verify/<name>`, for example [SRPT](https://newscience.ac/verify/SRPT?utm_source=github&utm_medium=readme&utm_campaign=lookup) or [imlifidase](https://newscience.ac/verify/imlifidase?utm_source=github&utm_medium=readme&utm_campaign=lookup). As JSON: `https://newscience.ac/api/v1/verify-trial?q=SRPT`. No key.
- [Six clinical datasets, CSV and Parquet](https://doi.org/10.5281/zenodo.25679262) (version 1.1.1, with corrected FDA dates)
- [JPM meeting planner for Excel and the browser](https://github.com/founden-bot/jpm-healthcare-conference-2027#plan-coverage-by-company) to divide talks among colleagues and prepare questions from upcoming filings and trial results
- **J.P. Morgan Healthcare Conference 2027 Schedule (98 presenting companies, Jan 11 to 14, 2027):** https://newscience.ac/jpm-healthcare-conference-2027?utm_source=github&utm_medium=readme&utm_campaign=clinical-trial-readouts
- **Biotech Catalyst Calendar 2027 (conference talks, expected trial results and FDA dates by company):** https://newscience.ac/biotech-catalyst-calendar?utm_source=github&utm_medium=readme&utm_campaign=clinical-trial-readouts
- **Weekly Primary-Source Biotech Briefing (Substack):** https://newscienceac.substack.com
- **Same-day change alerts, drug dossiers & API keys:** https://newscience.ac/pricing?utm_source=github&utm_medium=readme&utm_campaign=clinical-trial-readouts
