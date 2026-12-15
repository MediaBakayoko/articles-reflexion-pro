# Why Bayesian Relative Risk Tells a Different Story Than Raw Rates: The Case of Child Mortality in Cote d'Ivoire

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

December 15, 2026

**Abstract**

Ranking territories by raw child mortality rate is the most common method in public health
reporting, and it is also the most misleading one as soon as sample sizes differ across
districts. A small district with a few extra deaths by statistical chance can look as alarming
as a large district with a genuine structural excess risk, even though the two situations call
for different responses. This document presents a Bayesian spatial analysis (BYM model,
Besag-York-Mollie) of child mortality in Cote d'Ivoire using 2021 DHS data, compared against
three simpler approaches (standardized ratio, spatial autoregressive regression, spatial error
model), to illustrate why the ranking of priority territories shifts depending on the chosen
method, and what that means concretely for intervention targeting.

## 1. Introduction

A raw child mortality rate per district is a simple division: deaths before age one over live
births. That statistic does not distinguish between two very different sources of variation. The
first is sampling noise: with a moderate number of observed births per district, a high rate can
simply reflect a statistical fluctuation with no lasting territorial meaning. The second is a
genuine structural excess risk, tied to healthcare access, maternal education, or local poverty,
which would persist if the same district were observed over a longer period. A raw ranking
blends both without distinguishing them, which can lead to targeting a costly intervention at a
territory whose high rate was only a statistical accident, while a territory with a more modest
but real structural risk stays off the radar.

## 2. Four Ways to Read the Same Data

Four methods were applied to the same DHS Cote d'Ivoire 2021 data (14 districts, 450 to 1,080
births per district) to compare their conclusions<sup>1</sup>.

The **standardized mortality ratio** (SMR) divides observed deaths by expected deaths under the
national average rate, with no statistical or spatial correction. It is the equivalent of a raw
ranking, normalized for demographic structure.

**Spatial autoregressive regression** (SAR) adds a spatial dependency directly on the observed
variable: a district's rate is modeled as partly explained by its neighbors' rates<sup>2</sup>.
On this data, the spatial dependency coefficient is moderate (rho = 0.345, pseudo-R2 = 0.646),
confirming a genuine geographic clustering of risk, not just noise randomly distributed across
the map.

The **spatial error model** (SEM) places the spatial dependency in the error term rather than on
the observed variable itself<sup>3</sup>, once covariates are included (household poverty,
maternal non-education, rurality). The coefficient obtained is near-zero (lambda = -0.035,
pseudo-R2 = 0.606): once these three covariates are accounted for, almost no residual spatial
structure remains to explain. Concretely, this means the geographic clustering of risk is not a
contagion or proximity effect in itself, but a reflection of the fact that poverty, lack of
maternal education, and rurality are themselves geographically clustered.

The **BYM model** (Besag-York-Mollie, 1991) treats deaths as a Poisson count process and
combines a structured spatial effect (statistical strength borrowed from neighboring districts)
with an unstructured effect specific to each district<sup>4</sup>. Unlike the SMR, it does not
treat each rate as an isolated estimate: a district with small sample sizes has its estimate
partly pulled toward its neighbors' and the national average, reducing the risk of a false alarm
driven purely by sampling chance.

## 3. What the Bayesian Correction Actually Changes

On this specific dataset, SMR and BYM estimates remain broadly close, because district sample
sizes are large enough (450 to 1,080 births) that Bayesian strength-borrowing has only a limited
smoothing effect. The national crude rate is 65.5 per 1,000 live births. Three districts show a
statistically significant excess risk under BYM, meaning a 95% credible interval entirely above
1: Denguele (RR=1.51, 95%CI[1.24,1.80]), Woroba (RR=1.46, 95%CI[1.18,1.77]), Montagnes
(RR=1.30, 95%CI[1.05,1.58]).

The closeness between SMR and BYM here is not a general guarantee. Bayesian smoothing acts more
strongly the smaller the local sample sizes are: a finer administrative breakdown (communes
rather than districts, or a country with smaller spatial units) would produce a more visible gap
between a misleading raw ranking and a corrected BYM estimate<sup>5</sup>. It is precisely in
this sparse-data regime, common in subnational health analyses across West Africa, that the
distinction between noise and structural signal becomes most critical for resource allocation.

## 4. The Pitfall of Ranking by Overlapping Confidence Intervals

A common practice is to rank territories from worst to best rate and select the top N for a
targeted intervention, without checking whether the gap between the first and the tenth is
statistically defensible. When the credibility intervals of neighboring ranks overlap widely, the
exact ranking order is largely arbitrary and sensitive to the observation year's noise. The truly
informative test is not "which district has the highest rate," but "which districts have a
credible interval entirely above 1, and which only have a partially overlapping interval." On
this dataset, that distinction reduces a ranked list of 14 districts to 3 statistically
defensible cases, with the other 11 not distinguishable from the national average given
estimation uncertainty.

## 5. Practical Tips for Territorial Risk Analysis in Public Health

These recommendations target the pitfalls identified above. Their relevance depends on sample
size and the number of available spatial units.

1. **Never rank on the raw rate alone.** Systematically report a confidence or credible interval
   alongside each rate, and rank on the interval's lower bound rather than on the point estimate.
2. **Check interval overlap before setting an intervention threshold.** If the tenth territory's
   interval widely overlaps the first's, the selection threshold is arbitrary, not statistical.
3. **Compare at least two models of a different nature.** A linear spatial model (SAR/SEM) and a
   Bayesian count model (BYM) answer complementary questions: raw spatial dependency versus
   dependency explained by observed covariates.
4. **Test whether the spatial pattern survives adding covariates.** If the SEM's spatial
   coefficient collapses once covariates are included (as here), the real lever for action is on
   those covariates (poverty, education, healthcare access), not on an undifferentiated
   territorial treatment.
5. **Document the Bayesian smoothing's sensitivity to sample size.** With smaller or more
   numerous spatial units, explicitly flag that BYM will correct the raw ranking more strongly,
   and plan a re-reading of the final ranking accordingly.
6. **Do not interpret a credible interval just below 1 as a protected territory.** The absence of
   statistical significance is not proof of absence of risk, only proof of uncertainty not yet
   resolved with available sample sizes.

## 6. Conclusion

The choice of statistical method is not a minor technical detail: it directly determines which
territories receive priority attention and which remain invisible. On this dataset, the Bayesian
correction reduces a list of 14 seemingly concerning districts to 3 statistically defensible
cases, while showing that most of the observed spatial pattern is explained by measurable
socioeconomic covariates rather than an intrinsic geographic dependency. Treating this
methodological choice as a full step of the analysis in its own right, documented and justified,
avoids confusing sampling chance with a public health emergency.

---

### Acknowledgments

I thank the monitoring-and-evaluation and spatial statistics teams with whom I was able to
compare this methodological reading of the DHS data.

### References

1. Besag, J., York, J., & Mollie, A. (1991). "Bayesian Image Restoration, with Two Applications
   in Spatial Statistics." *Annals of the Institute of Statistical Mathematics*, 43(1), 1-20.
2. Anselin, L. (1988). *Spatial Econometrics: Methods and Models*. Kluwer Academic Publishers.
3. LeSage, J., & Pace, R. K. (2009). *Introduction to Spatial Econometrics*. CRC Press.
4. Lawson, A. B. (2013). *Bayesian Disease Mapping: Hierarchical Modeling in Spatial
   Epidemiology* (2nd ed.). CRC Press.
5. Clayton, D., & Kaldor, J. (1987). "Empirical Bayes Estimates of Age-Standardized Relative
   Risks for Use in Disease Mapping." *Biometrics*, 43(3), 671-681.
6. Institut National de la Statistique (Cote d'Ivoire) & ICF. (2022). "Enquete Demographique et
   de Sante de Cote d'Ivoire 2021 (DHS-8)." Rockville, Maryland, USA.
7. Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., & Rubin, D. B. (2013).
   *Bayesian Data Analysis* (3rd ed.). CRC Press.
