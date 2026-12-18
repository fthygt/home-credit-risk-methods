# From an analytical question to a review policy

## Descriptive and statistical work

Start with denominators. Show segment size alongside the observed rate and report missing coverage. A large volume can coexist with a low rate. Exposure alone cannot establish realized losses.

For two independent groups, define the target contrast before testing. A difference in proportions communicates absolute magnitude. Give an interval alongside the estimate. If observations repeat within a person or time period, choose an analysis that accounts for dependence. For a predeclared family of tests, consider Holm adjustment and report all comparisons.

Use regression to explore adjusted associations. Check support, separation, missing-data assumptions and sensitivity to exclusions. Mark unsupported estimates as unavailable. An adjusted association alone cannot demonstrate the effect of an intervention.

## Model comparison

Reserve data for evaluation. Use training folds for preprocessing, validation for threshold selection and a locked test set for the final comparison. Check for time leakage and repeated entities across partitions. When outcomes are rare, report Average Precision alongside the base rate. ROC-AUC describes ranking discrimination. Neither measure specifies a review budget.

For a budget of k slots, compare the top k records under each ranking on the same cohort. Document ties. Precision measures the fraction of reviewed records with the outcome. Recall measures the fraction of all observed outcomes captured. If the denominator is empty, report the measure as undefined. A good ranking may be poorly calibrated. Check probability reliability separately.

The [parcel example](../examples/capacity.py) uses fixed priorities and fictional labels. It illustrates arithmetic only. It cannot estimate deployment performance, economic impact or a suitable credit policy.

## Responsible use

Examine subgroup coverage, calibration and error rates with uncertainty. Watch for proxy variables and distribution shift. Independent validation, legal and privacy review, human oversight and meaningful appeal mechanisms are prerequisites for any separate consequential use. No loan decision is made here.

[Overview](../README.md)
