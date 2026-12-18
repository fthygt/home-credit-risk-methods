# Home Credit Default Risk | Methods portfolio

**How should a team compare risk rankings when reviewers have a fixed number of slots?**

Fatih, Kübra and Doğuhan worked together on an educational credit risk project covering data engineering, statistical analysis, predictive modeling and reporting. This companion illustrates the methods with an independent parcel inspection exercise. It contains no competition observations, trained models or credit performance results.

[Architecture](docs/design.md) · [Evaluation guide](docs/evaluation.md) · [Synthetic SQL](examples/events.sql) · [Python exercise](examples/capacity.py)

## Team project

The team used BigQuery and dbt for data modeling, Python and scikit-learn for analysis and modeling, and Looker Studio for reporting. Fatih authored project pull requests covering diagnostic analysis, hypothesis testing, offline experiments and dashboard data preparation. The project was a shared effort.

The examples here use only Python and SQLite. They show how to keep decision records aligned and how to compare two queues without relying on a private environment.

## Two questions for a technical review

1. **Who is represented in the table?** If a record with several events appears several times, an apparent change in risk may reflect a join error. Aggregate before joining and test the resulting grain.
2. **Who fits in the queue?** A ranking metric integrates performance over many thresholds. Review teams operate at a particular capacity. Compare alternatives at the same workload, then examine the errors.

## Try the synthetic example

A fictional workshop can inspect a limited number of parcels. Its two hand-written priority lists are teaching fixtures. No rankings were learned from data. Run from the repository root using Python 3.11 and standard SQLite support.

```bash
python examples/capacity.py
python -m unittest discover -s tests
```

The exercise keeps a parcel with no history, ignores events at or after the decision time and compares two priority lists. Change the review budget to see which cases move into the queue. Output describes only fictional parcels and has no relationship to measured credit risk.

### What to look for

| Fictional parcel | What the SQL should preserve |
|---|---|
| Birch | Two eligible observations, one marked damaged |
| Cedar | A measured zero damage rate |
| Elm | An earlier event that became visible too late to use |
| Pine | A visible event with no recorded damage assessment |

Elm and Pine both have unknown rates, for different reasons. Inspect the event and measurement counts before deciding how to treat a missing value. The two hand-written rankings are a separate illustration of review capacity. They are not predictions from the SQL output.

## Scope and attribution

The project topic comes from Home Credit's [Kaggle competition](https://www.kaggle.com/competitions/home-credit-default-risk). See the [official data description](https://www.kaggle.com/competitions/home-credit-default-risk/data) and [competition rules](https://www.kaggle.com/competitions/home-credit-default-risk/rules). These references provide context only. This independent educational portfolio does not imply sponsorship or endorsement.

No competition data or rights in third-party materials are provided. This is a methods demonstration, unsuitable for making credit decisions.
