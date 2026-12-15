# Why a Bayesian Model Cannot Compensate for an Event That Is Too Rare: The Case of Maternal Mortality in Cote d'Ivoire

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

December 15, 2026

**Abstract**

Hierarchical Bayesian models such as BYM (Besag-York-Mollie) are often presented as a general
solution to the small-sample problem in territorial risk mapping, because they borrow statistical
strength from neighboring areas to stabilize fragile local estimates. This document uses a
maternal mortality analysis in Cote d'Ivoire, estimated through the indirect sisterhood method
from 220 reconstructed deaths across 14 districts (3 to 31 deaths per district), to show a real
limit of this strength-borrowing: beyond a certain rarity threshold, Bayesian smoothing reduces
noise but cannot produce enough precision to detect a protective risk, even when such a risk
genuinely exists on the ground.

## 1. Introduction

Maternal mortality is, by statistical construction, a rare event even in a large population: it
affects a small number of women relative to the total number of births or women of reproductive
age. Standard household surveys, designed to measure more frequent indicators (child mortality,
healthcare service use), generally do not collect a direct sample large enough to produce
reliable subnational maternal mortality estimates. This is why the World Health Organization has
recommended the indirect sisterhood method for decades<sup>1</sup>: each surveyed woman reports
the vital status of each of her adult sisters, multiplying the number of indirect "witnesses"
without multiplying the survey's cost.

## 2. Reconstructing a Rare Event from Indirect Witnesses

In Cote d'Ivoire (DHS 2021), 14,877 surveyed women allowed reconstructing the history of 68,284
sisters, among whom 220 pregnancy-related deaths were identified (during pregnancy, childbirth,
or within two months postpartum). Broken down across the 14 DHS districts, this yields raw counts
of 3 to 31 deaths per district, averaging 15.7. These are small numbers, but not zeros: a count
model remains applicable, provided the resulting uncertainty is reported transparently rather
than hidden behind a reassuring point estimate.

## 3. The Check That Must Precede the Model Choice

Before imposing a Bayesian spatial model, an often-overlooked step is verifying whether per-unit
counts are sufficient for modeling to be meaningful, and whether a simpler count model (homogeneous
Poisson) would already be adequate. A preliminary Poisson regression on this data gives a Pearson
dispersion ratio of 3.84, well above 1<sup>2</sup>. This overdispersion confirms substantially
more variability than a homogeneous Poisson process would predict, which is precisely what
justifies resorting to the BYM model's unstructured random effect rather than a simple Poisson.

## 4. What BYM Manages to Detect Despite the Rarity

The BYM model identifies 3 districts with statistically significant excess risk (95% credible
interval entirely above 1): Denguele (relative risk 1.87, 95%CI[1.26,2.60]), Bas-Sassandra
(relative risk 1.58, 95%CI[1.07,2.19]), Montagnes (relative risk 1.56, 95%CI[1.06,2.19])<sup>3</sup>.
This pattern largely overlaps with the first two projects in this series (child mortality,
territorial poverty), concentrated in the Northwest and West, with the addition here of the
Southwest (Bas-Sassandra), a rural area with likely limited access to obstetric care facilities.

## 5. What BYM Fails to Detect, and Why That Is Informative

No district reaches statistical significance on the protective side here: it is impossible to
confidently claim any district has a significantly lower-than-average risk. This is a direct
consequence of event rarity: credible intervals remain wide (0.53 to 1.34 in width across
districts) even after Bayesian smoothing. This result is not a modeling failure, but an honest
limitation to acknowledge: the World Health Organization itself recognizes that subnational
maternal mortality estimates typically require pooling multiple successive surveys to gain
precision<sup>4</sup>. A Bayesian model can reduce sampling noise, but it cannot create
statistical information that does not exist in the raw data: with only 220 events spread across
14 units, the resolution limit of the data collection design is reached, regardless of how
sophisticated the model used to analyze it is.

## 6. An Additional Limitation on the Denominator, Not Just the Numerator

The ratio calculated here is a proxy, not an official estimate from the World Health Organization
or the United Nations Inter-agency Group for Maternal Mortality Estimation. The denominator used
(number of surveyed women) is a simplified approximation of the true demographic denominator
(sibling person-years of exposure), which would require a more complex cohort
reconstruction<sup>5</sup>. This proxy allows comparing relative disparities between districts,
not producing an official absolute figure.

## 7. Practical Tips for Modeling a Rare Event at the Territorial Level

These recommendations target the limitation identified above. Their scope extends beyond
maternal mortality: any count indicator with low per-unit counts deserves the same caution.

1. **Check for overdispersion before choosing between a simple Poisson and a hierarchical
   model.** A dispersion ratio close to 1 does not justify the added complexity of a BYM.
2. **Systematically report credible interval widths, not just significant cases.** The absence
   of a significant protective district is as important a piece of information as the presence
   of significant at-risk districts.
3. **Never present the relative ratio as an official absolute estimate** when the denominator is
   an approximation, regardless of how sophisticated the numerator estimation method is.
4. **Explicitly acknowledge the resolution limit of the data collection design**, rather than
   implying a more sophisticated model could compensate for a structurally too-small number of
   events.
5. **Consider pooling multiple successive surveys or neighboring countries** when the required
   precision exceeds what a single national survey cycle allows, following the methodological
   recommendations of relevant international agencies.

## 8. Conclusion

In this specific case, the BYM model succeeded in detecting 3 districts with statistically
defensible excess maternal mortality risk despite small sample sizes, a genuine achievement of
Bayesian smoothing. But it did not, and could not, detect districts with significantly protective
risk, because the necessary information simply did not exist in the available raw data.
Distinguishing what the model corrects (sampling noise) from what it cannot create (absent
statistical information) is a necessary discipline to avoid over-interpreting methodological
sophistication as a guarantee of precision.

---

### Acknowledgments

I thank the demographer and health statistics colleagues with whom I was able to compare this
methodological reading of the DHS data.

### References

1. World Health Organization. (2013). "The Sisterhood Method for Estimating Maternal Mortality:
   Guidance Notes for Potential Users." Geneva: WHO.
2. Cameron, A. C., & Trivedi, P. K. (2013). *Regression Analysis of Count Data* (2nd ed.).
   Cambridge University Press.
3. Besag, J., York, J., & Mollie, A. (1991). "Bayesian Image Restoration, with Two Applications
   in Spatial Statistics." *Annals of the Institute of Statistical Mathematics*, 43(1), 1-20.
4. World Health Organization, UNICEF, UNFPA, World Bank Group, & United Nations Population
   Division. (2023). "Trends in Maternal Mortality 2000 to 2020." Geneva: WHO.
5. Graham, W., Brass, W., & Snow, R. W. (1989). "Estimating Maternal Mortality: The Sisterhood
   Method." *Studies in Family Planning*, 20(3), 125-135.
6. Institut National de la Statistique (Cote d'Ivoire) & ICF. (2022). "Enquete Demographique et
   de Sante de Cote d'Ivoire 2021 (DHS-8)." Rockville, Maryland, USA.
