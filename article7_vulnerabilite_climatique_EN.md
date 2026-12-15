# Why a Positive Correlation Between Exposure and Adaptive Capacity Contradicts the Double-Burden Hypothesis: The Case of Climate Vulnerability in Cote d'Ivoire

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

December 15, 2026

**Abstract**

The climate "double burden" hypothesis, widely echoed in IPCC- and ND-GAIN-type vulnerability
frameworks, assumes that the territories most exposed to climate shocks are also, generally,
those with the weakest adaptive capacity, creating a cumulative effect that worsens final
vulnerability. This document directly tests this hypothesis in Cote d'Ivoire using a composite
index built across the 14 DHS districts, combining climate remote sensing (CHIRPS, MODIS) and
socioeconomic data. The empirical result contradicts the double-burden hypothesis: the
correlation between exposure and adaptive capacity is positive (r = +0.463), meaning it is not
the exposure-adaptation cumulative effect driving territorial vulnerability upward, but
primarily the socioeconomic sensitivity component (poverty, rurality), a distinction that
directly changes the type of intervention to prioritize.

## 1. Introduction

The IPCC conceptual framework decomposes climate vulnerability into three distinct components:
exposure (what the territory physically experiences in terms of climate shocks), sensitivity
(its socioeconomic fragility against these shocks), and adaptive capacity (its resources to cope
with them)<sup>1</sup>. An intuitive hypothesis, often presented as self-evident in climate
advocacy discourse, is that these three components mutually worsen each other in the same
territories: the most exposed areas would structurally also be the least equipped to adapt,
because climate exposure and underdevelopment share common causes (remoteness, isolation,
historical poverty). This hypothesis deserves empirical testing before being used to target
interventions, because it is not a logical necessity: nothing prevents, in theory, a heavily
exposed area from also having relatively developed adaptive capacity, or the reverse.

## 2. Building a Testable Index, Not Just a Descriptive One

A composite index was built following the classic three-component decomposition. Exposure
combines surface temperature (MODIS), rainfall anomaly relative to the 2000-2020 mean (CHIRPS),
and vegetation stress (inverse NDVI). Sensitivity combines the percentage of poor households and
the percentage of rural population (DHS 2021). Adaptive capacity combines the electrification
rate and household size, used as a proxy for per-capita resources<sup>2</sup>. Unlike a single
aggregated index, this construction allows testing the relationship between components rather
than only ranking territories on a final score.

## 3. The Result That Contradicts the Double-Burden Hypothesis

The correlation computed between the exposure score and the adaptive capacity score, at the 14
district level, is +0.463. This is the opposite of what the double-burden hypothesis would
predict: the territories most exposed to climate shocks are not, on average, those with the
weakest adaptive capacity. Moran's I further confirms that final vulnerability does form
significant geographic clusters (I=0.325, p=0.006), ruling out a pure statistical chance
explanation: the territorial clustering of vulnerability is real, but it is not carried by the
mechanism one might intuitively assume.

The districts leading the final vulnerability ranking (Woroba, index 1.04; Savanes, 0.95;
Sassandra-Marahoue, 0.92; Denguele, 0.91) are the same territories already leading the previous
projects in this series (child mortality, poverty, maternal mortality). This systematic overlap
suggests it is the socioeconomic sensitivity component (poverty, rurality), not the
exposure-adaptation combination, driving final climate vulnerability upward in these territories.

## 4. Why This Result Is Not an Administrative-Boundary Anomaly

One possible explanation for this positive correlation is that electrification and per-capita
resources, used here as a proxy for adaptive capacity, depend more on the history of
infrastructure investment than on actual climate exposure. A district may have been electrified
for economic or political reasons unrelated to its level of climate exposure, which mechanically
explains the absence of the expected negative correlation. This does not mean the climate double
burden never exists elsewhere: it is documented in certain global contexts, particularly when
exposure and underdevelopment share a very pronounced common historical cause (remote desert
areas, isolated small island states)<sup>3</sup>. The Ivorian result simply reminds us that this
hypothesis must be empirically verified for each geographic context, rather than assumed a
priori as a general law.

## 5. Why This Distinction Changes the Recommended Intervention

If vulnerability resulted from an exposure-adaptation cumulative effect, strengthening adaptation
infrastructure (water resilience, agricultural diversification) in the most exposed areas would
be the logical priority. Since the empirical result shows socioeconomic sensitivity dominates,
strengthening adaptation infrastructure alone without simultaneously addressing structural
poverty and rurality would likely produce only a limited effect on final vulnerability: the same
territories would remain vulnerable due to their socioeconomic fragility, even with better
technical preparedness against climate shocks.

## 6. Practical Tips for Analyzing a Double-Burden Hypothesis

These recommendations target the untested intuitive-confirmation risk identified above. Their
scope extends beyond Ivorian climate vulnerability: any hypothesis of cumulation between two
vulnerability dimensions deserves the same correlation test before being used to target a policy.

1. **Decompose the composite index into its components before aggregating it into a final
   score.** A single score hides the relationship between its components, which is often the
   most useful information for targeting an intervention.
2. **Explicitly compute the correlation between exposure and adaptive capacity before assuming a
   cumulative effect.** The double-burden hypothesis is not a universal law; it depends on the
   local context of infrastructure investment.
3. **Identify which component actually drives the final ranking.** If the territories leading the
   vulnerability ranking are also those leading poverty and mortality rankings, the
   socioeconomic component likely dominates the result.
4. **Do not map a technical adaptation policy onto a socioeconomic sensitivity diagnosis.** The
   two problems call for different levers of action (climate infrastructure versus structural
   poverty reduction).
5. **Check the result's robustness across other geographic breakdowns when possible.** A
   positive or negative correlation observed at the scale of 14 large administrative units may
   reverse at a finer scale (commune level), which deserves testing before generalizing.

## 7. Conclusion

The climate double-burden hypothesis, often presented as self-evident, does not hold
systematically across all geographic contexts. In Cote d'Ivoire, the positive correlation
observed between exposure and adaptive capacity (+0.463) shows that final territorial
vulnerability is primarily carried by socioeconomic sensitivity, not by a mechanical cumulation
of exposure and lack of adaptive resources. This distinction, empirically verifiable at low cost
as soon as the composite index is decomposed into its components, should precede any
intervention targeting based on an untested cumulation hypothesis.

---

### Acknowledgments

I thank the climatologist and spatial statistics colleagues with whom I was able to compare this
methodological reading of the CHIRPS, MODIS, and DHS data.

### References

1. Intergovernmental Panel on Climate Change (IPCC). (2014). "Climate Change 2014: Impacts,
   Adaptation, and Vulnerability." Cambridge University Press.
2. Chen, C., Noble, I., Hellmann, J., Coffee, J., Murillo, M., & Chawla, N. (2015). "University
   of Notre Dame Global Adaptation Index: Country Index Technical Report." ND-GAIN.
3. Adger, W. N. (2006). "Vulnerability." *Global Environmental Change*, 16(3), 268-281.
4. Funk, C., et al. (2015). "The Climate Hazards Infrared Precipitation with Stations
   (CHIRPS)." *Scientific Data*, 2, 150066.
5. Institut National de la Statistique (Cote d'Ivoire) & ICF. (2022). "Enquete Demographique et
   de Sante de Cote d'Ivoire 2021 (DHS-8)." Rockville, Maryland, USA.
6. Eakin, H., & Luers, A. L. (2006). "Assessing the Vulnerability of Social-Environmental
   Systems." *Annual Review of Environment and Resources*, 31, 365-394.
