# Why a Significant Spatial Cluster Does Not Prove What It Seems to Prove: The Case of Territorial Poverty in Cote d'Ivoire

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

December 15, 2026

**Abstract**

Detecting a significant spatial cluster (Moran's I, LISA classification) is often wrongly
presented as proof of a contagion or geographic diffusion effect between neighboring
territories. This document uses a territorial poverty analysis in Cote d'Ivoire to illustrate a
common interpretation pitfall: a significant Moran's I (I=0.354, p=0.006) confirms a non-random
geographic clustering exists, but says nothing about its underlying mechanism. By adding a
spatial regression and comparing a model with observed dependency (SAR) to a model with residual
dependency (SEM), it becomes possible to determine whether the cluster reflects genuine
neighborhood diffusion or simply regionally shared factors, a distinction that radically changes
the public policy response worth considering.

## 1. Introduction

Global spatial autocorrelation, measured by Moran's I, tests a specific hypothesis: is a
variable's value in one spatial unit correlated with its neighbors' values more than would be
expected under a purely random distribution across the map<sup>1</sup>. A significant index
rejects the hypothesis of no spatial structure. It says nothing, however, about where that
structure comes from. Three very different mechanisms can produce exactly the same high Moran's
I: genuine diffusion between neighbors (a phenomenon physically spreading, such as an epidemic or
labor migration), a common shock shared across an entire region with no neighborhood interaction
at all (shared terrain, shared remoteness from the main road network, shared administrative
history), or a simple artifact of the administrative boundaries aggregating already internally
homogeneous zones. Conflating these three mechanisms leads to very different, and often poorly
targeted, public policies if the error is not corrected.

## 2. What Moran's I Actually Confirms About Ivorian Poverty

The territorial poverty analysis, measured by the DHS wealth quintile aggregated by district
(14 districts, Cote d'Ivoire 2021), produces a Moran's I of 0.354, significant at p=0.006 over
999 permutations<sup>2</sup>. Ivorian poverty is therefore not randomly distributed on the map:
it forms statistically detectable geographic concentrations. The local classification (LISA)
identifies two clusters significant at p<0.05: a "High-High" cluster (Montagnes, Woroba) and a
"Low-Low" cluster (Abidjan), with a broader but individually less significant area covering the
Northwest, West, and Center-West in high poverty, versus the Southeast in low poverty<sup>3</sup>.

So far, the analysis only allows one claim: Ivorian poverty is spatially clustered. It does not
yet allow a claim about why.

## 3. The Test That Settles It: Does the Dependency Survive Observed Covariates?

Spatial regression allows pushing the diagnosis further by comparing two model families that
place spatial dependency in different places<sup>4</sup>. The spatial autoregressive model (SAR)
places dependency directly on the observed variable: a district's poverty rate partly depends on
its neighbors' rates, even after including explanatory covariates. The spatial error model (SEM)
places dependency only in what remains unexplained once covariates are included.

On this data, a simple linear regression (electrification, rurality, household size) already
explains 91.5% of the variance (R2=0.915), and this model's residuals show no further
significant spatial autocorrelation (residual Moran's I = -0.055, p=0.72). The SAR model confirms
a direct neighborhood effect (rho=0.373, significant), while the SEM model shows no notable
improvement over the simple OLS (lambda=-0.257, pseudo-R2=0.915, close to the OLS's R2). In other
words, once electricity access and rurality are accounted for, almost no residual spatial
structure remains to explain. The cluster detected by Moran's I is therefore not primarily a
diffusion effect between neighbors, but a reflection of the fact that infrastructure access and
rurality are themselves regionally clustered.

## 4. Why This Distinction Changes the Recommended Public Policy

If the poverty cluster resulted from a genuine neighborhood diffusion mechanism (migration of
poor labor, economic spillover effects between adjacent districts), a targeted intervention in a
single district could have positive spillover effects on its neighbors, justifying concentrated
investment in a regional anchor point. If, as these results suggest, the cluster mainly reflects
shared factors (electrification, rurality) distributed across an entire area, a one-off
intervention in a single district would likely have no measurable spillover effect on its
neighbors: every district in the cluster needs its own improvement in infrastructure access, not
a proximity effect from a better-served neighbor.

## 5. Practical Tips for Interpreting a Spatial Cluster

These recommendations target the interpretation pitfall identified above. Their scope extends
beyond Ivorian poverty: any significant Moran's I published without this second layer of
analysis deserves the same reading caution.

1. **Never present a significant Moran's I as proof of geographic diffusion or contagion without
   a complementary test.** The index confirms a spatial structure, not its mechanism.
2. **Always compare a SAR model to a SEM model with the same covariates.** If the SEM's spatial
   coefficient collapses once covariates are included while SAR remains significant, this
   suggests genuine direct dependency between units rather than a simple shared shock.
3. **Check whether a simple non-spatial regression already explains most of the pattern.** If a
   classic OLS model's residuals no longer show significant spatial autocorrelation, the
   initially observed cluster is largely an artifact of regionally shared covariates, not a
   standalone spatial phenomenon.
4. **Do not over-interpret individually non-significant LISA clusters.** With a small number of
   spatial units (14 districts here), only a few clusters will reach individual significance at
   p<0.05, even when the overall visual pattern is clear and consistent on the map.
5. **Match the intervention type to the identified mechanism, not to the visual cluster alone.**
   A cluster explained by shared covariates calls for an intervention distributed across every
   unit in the cluster, not a concentrated investment betting on an undemonstrated neighborhood
   spillover.

## 6. Conclusion

A significant Moran's I is a starting point, not a conclusion. In the case of Ivorian
territorial poverty, it confirms a real geographic clustering, but the finer analysis (compared
spatial regression, residuals of a covariate model) reveals that this clustering is primarily
carried by regionally shared factors (electricity access, rurality), not an autonomous
neighborhood diffusion mechanism. This distinction, often ignored in reports that stop at the
first significant Moran's I, directly determines what type of public policy is likely to be
effective.

---

### Acknowledgments

I thank the economist and spatial statistics colleagues with whom I was able to compare this
methodological reading of the DHS data.

### References

1. Moran, P. A. P. (1950). "Notes on Continuous Stochastic Phenomena." *Biometrika*, 37(1/2),
   17-23.
2. Anselin, L. (1995). "Local Indicators of Spatial Association: LISA." *Geographical Analysis*,
   27(2), 93-115.
3. Institut National de la Statistique (Cote d'Ivoire) & ICF. (2022). "Enquete Demographique et
   de Sante de Cote d'Ivoire 2021 (DHS-8)." Rockville, Maryland, USA.
4. LeSage, J., & Pace, R. K. (2009). *Introduction to Spatial Econometrics*. CRC Press.
5. Anselin, L. (1988). *Spatial Econometrics: Methods and Models*. Kluwer Academic Publishers.
6. Elhorst, J. P. (2010). "Applied Spatial Econometrics: Raising the Bar." *Spatial Economic
   Analysis*, 5(1), 9-28.
