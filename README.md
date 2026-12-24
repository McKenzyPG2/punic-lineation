# Dividing the Dedication

Space, Language and Lineation on the Votive Stelae of Punic Carthage

Research code for Pavel Golubev’s working paper. The question is whether allowing the first two written spans to resemble one another improves prediction of the two breaks after accounting for available space and word boundaries.

## What runs today

This development version audits the exploratory opening-pair summaries from saved model predictions. Python 3.12, standard library only. Run from the repository root.

```sh
python -m unittest discover -s tests
python scripts/reproduce.py /path/to/pair_predictions.json
```

The tests use invented data. The second command requires the local prediction export. It also accepts a local ZIP containing that file at its root. Keep research archives outside the repository. No photograph, private export or Workbench installation is included.

## What the numbers mean

For each held-out inscription, M2 uses estimated capacity and word divisions. M3 adds a term for the absolute difference in estimated spans. The script adds probabilities over candidate pairs with equal sign counts, then sums across inscriptions. It also averages the difference in natural log probability for the observed pair. Exponentiating this difference gives the geometric mean probability ratio.

The script checks summaries only. A complete replication still requires approved derived inputs, a source manifest, preprocessing, fitting, uncertainty estimates and figure scripts. The separate measured-field study remains unscored. No inference about a cutter’s intentions follows directly from the prediction gain.

## Sources and reporting

- [Louvre catalogue, edited by Hélène Le Meaux (2024)](https://livres.louvre.fr/steles-puniques-carthage/)
- [Prediction format and estimation settings](METHODS.md)
- [AI assistance and verification](AI_USE.md)

For each manuscript revision, identify the tables and figures supported by code, run the checks, and record remaining gaps. Cite a versioned archive when the publication release is deposited.
