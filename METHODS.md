# Opening pairs

The unit is one inscription. Rows 1 and 2 have an observable continuation on row 3. Similar spans can contain different numbers of signs.

## Prediction file

All lists share inscription order. Each model matrix contains a padded grid of conditional pair predictions normalised over valid pairs.

| Key | Meaning |
| --- | --- |
| cats | Unique catalogue identifiers |
| cand1[i][a] | Sign count of candidate first line a |
| cand2[i][a][b] | Sign count of candidate second line b given a |
| y[i] | Observed pair encoded as a times grid width plus b, zero based |
| logp[model][i][a][b] | Natural log probability rounded to four decimals, null for impossible or padded cells |

The observed equal-count test compares candidate lengths, since equal grid indices need not imply equal lengths. The audit checks mass within 0.00006 of one and uses stored values without rescaling. It cannot recover full-precision fitting coefficients.

## Exploratory fit documented in the working paper

For a candidate span W and capacity C the base score is −α softplus(C−W) − β softplus(W−C). Capacity uses catalogue width and separate offsets for rows 1 and 2. Word boundary and uncertainty indicators enter M2. M3 adds a learned coefficient on the absolute difference from the preceding span where available. Multiply the first-row distribution by each conditional second-row distribution and normalise over pairs with a continuation.

The sequential fits used at most 30 signs per candidate row, ten folds grouped by monument, seed 9 and L-BFGS-B with a 2,000-iteration limit. The objective adds 0.01 times the squared norm of the feature coefficients to mean negative log likelihood. The capacity and cost parameters are excluded from this penalty. The original score contrast used 2,000 monument bootstrap draws. These settings describe the exploratory fit only.
