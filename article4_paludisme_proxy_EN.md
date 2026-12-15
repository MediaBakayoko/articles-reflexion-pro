# Why a Self-Reported Indicator Can Remain a Poor Proxy Even When It Is Statistically Significant: The Case of Malaria in Cote d'Ivoire

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

December 15, 2026

**Abstract**

In the absence of available biological tests (blood smear, rapid diagnostic test), self-reported
fever in household surveys is often used as a substitute indicator for malaria in sub-Saharan
public health analyses. This document reports a direct empirical test of this practice in Cote
d'Ivoire, comparing household-reported fever prevalence (DHS 2021) to the actual *Plasmodium
falciparum* parasite prevalence estimated through Bayesian geostatistics (Malaria Atlas Project).
The resulting correlation is weak and negative (r = -0.265): reported fever does not track the
real geography of malaria, and it is precisely this measured weakness, not a flattering
prevalence figure, that constitutes the project's most useful result.

## 1. Introduction

A substitute indicator (proxy) is accepted in an analysis when the direct measure is
unavailable, too costly, or logistically impossible to collect. The implicit reasoning is that
the proxy, even imperfect, remains correlated with the quantity of interest, and that the
introduced error is acceptable noise rather than a structural bias. This reasoning is almost
never empirically verified before being applied, particularly when neither measure (proxy and
ground truth) is available for the same area and period. Cote d'Ivoire offers a rare opportunity
to run this test directly: two independent sources, one self-reported (DHS), the other modeled
from parasitological data (Malaria Atlas Project), cover the same geography and the same recent
period.

## 2. Two Measures of the Same Phenomenon, Two Radically Different Methods

The Malaria Atlas Project's *Plasmodium falciparum* prevalence (PfPR) is estimated through a
Bayesian geostatistical model combining thousands of historical parasitological survey points,
environmental covariates (temperature, rainfall, vegetation), and continuous spatial
interpolation<sup>1</sup>. It is also an indirect measure, but anchored on a real biological test
at its source.

Reported fever prevalence comes from the Demographic and Health Survey (DHS Cote d'Ivoire 2021):
mothers report whether their child had fever in the two weeks preceding the survey. No biological
test accompanies this report in the module used here<sup>2</sup>. Fever is a non-specific
symptom, shared by many infectious conditions (respiratory infections, gastroenteritis, teething
in young children), a confounding source long documented in the epidemiological
literature<sup>3</sup>.

## 3. The Result That Invalidates the Acceptable-Proxy Hypothesis

The correlation computed between the two measures, at the 14 DHS district level, is -0.265.
This figure has two distinct implications that must be carefully separated. First, the sign: a
negative correlation means the districts where fever is reported most often are not those where
actual parasite prevalence is highest, the opposite of what a good proxy should produce. Second,
the magnitude: even in absolute value, -0.265 remains a weak correlation, far from the threshold
at which a proxy would generally be accepted as a reasonable substitute for a direct
measure<sup>4</sup>.

This result does not invalidate fever as an individually informative clinical symptom: a
clinician facing a febrile child in a high-transmission zone is right to suspect malaria. What it
invalidates is the territorial aggregation of reported fever as an indicator for ranking at-risk
areas, precisely the use for which this proxy is most often mobilized in geographic public
health analyses when biological data is lacking.

## 4. Why This Result Is Not a Surprise Once the Geography Is Examined

Malaria and reported fever follow two distinct geographies in Cote d'Ivoire. The parasite
prevalence hotspot is central (Vallee du Bandama at 66%, Lacs at 51%), while the North and South
are relatively spared (Denguele 26%, Abidjan 26%). This geography differs from the first two
projects in this series (child mortality and territorial poverty), both concentrated in the
Northwest. Malaria follows its own ecology (temperature, humidity, larval habitats), distinct
from the socioeconomic determinants structuring poverty or maternal healthcare access. A poor,
underserved territory may very well fall outside the zone of intense parasite transmission, and
vice versa. Reported fever likely captures a mix of general morbidity (various infections,
healthcare access, parental perception of the symptom) that tracks poverty's geography more
closely than malaria's proper geography, which could explain the observed negative correlation
rather than a simple absence of relationship.

## 5. Practical Tips for Using Proxies in Spatial Public Health

These recommendations target the risk identified above. Their scope extends beyond malaria
alone: any territorially aggregated self-reported indicator deserves the same test before being
used to target an intervention.

1. **Test the proxy's correlation before using it, not after.** If an independent reference
   measure exists for part of the territory or an earlier period, compute the empirical
   correlation before building an entire analysis on the proxy.
2. **Never assume a widely used proxy from the literature is validated for the local context.**
   A proxy's validity depends on the prevalence of other causes of the symptom in the studied
   population, which varies by local epidemiological context.
3. **Explicitly document the absence of a biological test as a limitation, not a technical
   detail.** Clearly flag in any report that the indicator used is self-reported, not biological,
   with the known correlation level if available.
4. **Prefer a geostatistically modeled measure over a self-reported one when both are
   available**, even though the modeled measure is itself indirect: it is generally anchored on
   biological data at its source, unlike a symptomatic self-report.
5. **Treat a negative result as a scientific finding in its own right.** A proxy empirically
   invalidated and rigorously documented has more value for the community than the absence of
   verification or the silent use of an untested proxy.

## 6. Conclusion

The availability of an indicator is not proof of its validity for the intended use. In this
specific case, self-reported fever, widely used by default in malaria analyses in the absence of
biological tests, turns out to be a weak proxy, even pointing in the wrong direction relative to
actual parasite prevalence. This result does not discredit the practice of using household
survey data in spatial public health, but it does show that an empirical validation test of the
proxy should precede, not follow, its adoption in a territorial targeting analysis.

---

### Acknowledgments

I thank the epidemiologist and spatial statistics colleagues with whom I was able to compare this
methodological reading of the DHS and Malaria Atlas Project data.

### References

1. Weiss, D. J., et al. (2019). "Mapping the Global Prevalence, Incidence, and Mortality of
   Plasmodium falciparum, 2000-17: A Spatial and Temporal Modelling Study." *The Lancet*,
   394(10195), 322-331.
2. Institut National de la Statistique (Cote d'Ivoire) & ICF. (2022). "Enquete Demographique et
   de Sante de Cote d'Ivoire 2021 (DHS-8)." Rockville, Maryland, USA.
3. Chandramohan, D., Jaffar, S., & Greenwood, B. (2002). "Use of Clinical Algorithms for
   Diagnosing Malaria." *Tropical Medicine & International Health*, 7(1), 45-52.
4. Cohen, J. (1988). *Statistical Power Analysis for the Behavioral Sciences* (2nd ed.).
   Lawrence Erlbaum Associates.
5. Funk, C., et al. (2015). "The Climate Hazards Infrared Precipitation with Stations
   (CHIRPS)." *Scientific Data*, 2, 150066.
6. D'Acremont, V., Lengeler, C., & Genton, B. (2010). "Reducing Presumptive Treatment of
   Malaria in Children and Adults in Urban Settings: A Multi-Site Study." *Malaria Journal*, 10,
   107.
