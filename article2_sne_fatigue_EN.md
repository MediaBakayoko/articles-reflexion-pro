# Why Real-Time Dashboard-Driven Monitoring Feels More Draining Than Classic Field Monitoring

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

December 15, 2026

**Abstract**

Monitoring and evaluation (M&E) officers who move from a quarterly collect-analyze-report cycle
to continuous dashboard-driven oversight (Kobo, ODK, real-time synchronized Power BI dashboards)
encounter a familiar paradox: information flows faster and in greater volume, yet the project
officer ends the day more depleted, not less. The shift comes down to how the two work modes
engage attention, reward, and stress. Classic monitoring is organized into closed cycles with
predictable load, whereas real-time oversight holds the project officer in a continuous
vigilance mode where any anomaly alert or red-flag indicator can surface at any time, on no chosen
schedule. This document combines my field experience (GIS oversight of ministerial projects,
cocoa monitoring at Fairtrade Africa) with project-management and cognitive-science literature to
make sense of that pattern; the mapping is an informed hypothesis, so parts of it may not
generalize to every M&E setup.

## 1. Introduction

Two non-chemical drivers matter before invoking the brain's biochemistry. First, interpreting an
anomaly automatically flagged by a dashboard requires comprehension without direct context:
reconstructing what happened on the ground from an isolated figure (a rising non-response rate,
a GPS inconsistency) carries heavier cognitive load than observing it firsthand during a field
visit, with the surrounding context already built in. Second, continuous oversight strips out
low-load slack from classic M&E work: the windows between two collection missions once offered
attentional recovery; replacing them with an uninterrupted flow of alerts, data validation, and
arbitration leaves less room to decompress.

## 2. Closed Cycle Versus Continuous Vigilance

Classic monitoring and evaluation ties effort to outcome on a predictable rhythm. The project
officer plans a collection round, goes to the field, processes the data, produces a report by a
known deadline. Each cycle stage returns a closed, predictable result: the mission is done, the
report is submitted, the cycle restarts. Attention concentrates on a defined time window and
self-monitoring fades between cycles, which is why a well-planned quarter of monitoring can feel
sustainable despite the real workload<sup>1</sup>.

Real-time dashboard oversight reverses these conditions. The project officer configures alert
thresholds, waits for data to flow in (sometimes continuously from several sites at once), then
audits an anomaly they did not observe firsthand on the ground and decides whether it is real,
whether it warrants further verification, or whether to mobilize a field team urgently. That work
is evaluative by nature, so the prefrontal monitoring that a closed cycle lets rest between
missions stays active continuously. The role is closer to a risk controller's than to a field
investigator's: the project officer retains the final decision on what triggers action, but gives
up direct control over when the alert arrives while remaining accountable for the response.

This contrast holds best for routine monitoring (stable indicators, mature project). Classic field
monitoring also breaks its own rhythm when facing hard-to-reach areas, non-responding enumerators,
or degraded security contexts, where the outcome is slow and uncertain. Conversely, a well-tuned
real-time setup on a stable, already well-documented project (known area, stable
year-over-year indicators) can feel less draining than a repeated field mission. The practical
shift is that real-time oversight pulls routine monitoring toward the cognitive profile of crisis
management and alert triage.

## 3. The Unpredictable Alert Loop

A continuous collection system returns an alert, and that alert can signal a genuine field
problem, an inconsequential data-entry error, or a synchronization artifact, and the project
officer cannot reliably predict which one before verification. The quality of the underlying
quality-control plan (Kobo validation rules, cross-checked GPS) shifts the odds of catching the
right signal, making the exercise partly dependent on system design rather than purely random,
yet the uncertain payoff still resembles a *variable reward schedule*: dopamine neurons encode
the gap between expected and received reward<sup>2</sup>. An alert that turns out to be a false
positive 80% of the time is a repeated near-miss: frustrating in the moment (every alert still
needs checking), yet pulling the project officer to stay on watch, "one alert away" from the real
signal.

A related claim that often circulates in the development sector, that moving to real time
mechanically and proportionally improves decision quality, lacks solid evidence independent of
the underlying control plan's quality. What is documented instead in the information-management
literature is that perceived project mastery can drift from the density of available information
rather than from the soundness of decisions actually made<sup>3</sup>: a project officer can feel
better informed with a permanent data stream without the quality of their arbitration improving
proportionally.

## 4. The Cost of Context Switching

The brain cannot run two attention-demanding cognitive tasks in parallel; it switches between
them, and each switch costs measurable reorientation time<sup>4</sup>. Thoughts about an
unresolved alert, which Leroy (2009) calls *attention residue*, linger and lower performance on
the next task<sup>5</sup>. Monitoring several sites or projects simultaneously through dashboards
multiplies these switches. Because each site reports data on its own schedule (variable sync
frequency, local network quality), each alert is an interruption the project officer did not
choose.

Norepinephrine, the brain's main alertness chemical, helps explain why this feels so taxing.
Performance follows an inverted U: alertness sharpens focus up to a moderate level and hurts it
beyond that point<sup>6</sup>. Overseeing one project at a time tends to hold baseline alertness
near that moderate peak. Juggling multiple dashboards, anomaly notifications, and urgent
verification requests pushes baseline alertness past the peak, shifting the brain out of steady
focus and into a scattered, hyper-alert state that makes it harder to stay locked onto any single
file.

Unresolved alert thresholds can also spill past the end of the workday. Leaving an anomaly
unsettled increases affective rumination and impairs sleep quality<sup>7</sup>, and because
collection systems keep running in the background, checking or verifying an alert late at night
restarts the anticipation loop when arousal should be falling.

## 5. The Incoming Data Validation Influx

Continuous collection systems lower the cost of producing a data point far more than they lower
the cost of verifying one, turning quality control into a bottleneck at the M&E team level.
Verifying an anomaly flagged by a colleague or an enumerator compounds the mechanisms above: the
project officer did not observe the field situation firsthand, they still carry final validation
accountability, and each alert to process lands on someone else's schedule as an unchosen
interruption. Scanning large batches of plausible but not always accurate indicators for subtle
defects (duplicates, date inconsistencies, out-of-bounds GPS) is also a sustained vigilance task.
Human-factors research shows that prolonged vigilance is not merely boring; it consumes
attentional resources and induces measurable workload and stress<sup>8</sup>. High task load can
also push reviewers toward automation complacency when most reported indicators look
consistent<sup>9</sup>.

In multi-donor development project management (World Bank, institutional funders), this
bottleneck shows up concretely: the more mobile collection tools generate automatic feeds, the
more the M&E team must verify the growing volume before any official reporting, without human
validation time shrinking at the same pace as automatic collection time.

## 6. Practical Tips

These habits target the mechanisms above. Their usefulness varies with the type of project and
the maturity level of the monitoring setup.

1. **Limit the number of dashboards followed simultaneously.** One project with your full
   attention plus one background monitoring (a stable, already well-documented project) keeps
   the number of switches low. Mature projects that need no review before a fixed deadline cost
   little continuous attention, but still leave attention residue and create a larger
   verification spike as reporting approaches.
2. **Review alerts in batches.** For anomalies that do not block an urgent decision, mute instant
   notifications and check alerts at fixed times so that you, not the system, decide when to
   switch.
3. **Set a verification limit per anomaly.** If 2-3 cross-checks do not confirm an anomaly as
   real, classify it as documented statistical noise rather than continuing to investigate it
   indefinitely. This breaks the near-signal loop.
4. **Close out open anomaly cases.** When switching projects or at the end of the day, jot down
   the status of each anomaly under verification so that unfinished work doesn't keep occupying
   your attention. Set an evening cutoff for checking dashboards.
5. **Batch and bound data validation reviews.** Check batches of incoming data in one or two
   fixed windows a day instead of reacting to every notification. On the team side, keep batches
   of indicators to validate small and expect enumerators to document discrepancies before
   submission.
6. **Lean on deterministic verification.** Strong automatic validation rules (value ranges, GPS
   consistency, duplicate checks in Kobo/ODK) let the toolchain catch mechanical errors before
   you open the case. Every rule enforced automatically is one less check your attention has to
   run during the audit.
7. **Write clearer monitoring frameworks upfront.** Explicit alert thresholds, escalation
   trigger criteria, and a documented responsibility matrix set from project start reduce
   interpretation variance between two project officers facing the same alert.

## 7. Conclusion

Denser information flow only pays off when the judgment required to interpret it stays
sustainable. Real-time dashboard project oversight moves the scarce resource from collection
frequency to attention, making workflow hygiene and automated verification core project-management
constraints in their own right. Treating both deliberately keeps continuous vigilance from
turning into an unsustainable stream of interruptions.

---

### Acknowledgments

I thank my colleagues on the monitoring-and-evaluation and project-management teams with whom I
was able to compare these field observations.

### References

1. Dietrich, A. (2004). "Neurocognitive Mechanisms Underlying the Experience of Flow."
   *Consciousness and Cognition*, 13(4), 746-761.
2. Schultz, W., Dayan, P., & Montague, P. R. (1997). "A Neural Substrate of Prediction and
   Reward." *Science*, 275(5306), 1593-1599.
3. Mark, G., Gudith, D., & Klocke, U. (2008). "The Cost of Interrupted Work: More Speed and
   Stress." *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI
   '08)*, 107-110.
4. Rubinstein, J. S., Meyer, D. E., & Evans, J. E. (2001). "Executive Control of Cognitive
   Processes in Task Switching." *Journal of Experimental Psychology: Human Perception and
   Performance*, 27(4), 763-797.
5. Leroy, S. (2009). "Why Is It So Hard to Do My Work? The Challenge of Attention Residue When
   Switching Between Work Tasks." *Organizational Behavior and Human Decision Processes*,
   109(2), 168-181.
6. Aston-Jones, G., & Cohen, J. D. (2005). "An Integrative Theory of Locus Coeruleus-
   Norepinephrine Function: Adaptive Gain and Optimal Performance." *Annual Review of
   Neuroscience*, 28, 403-450.
7. Syrek, C. J., Weigelt, O., Peifer, C., & Antoni, C. H. (2017). "Zeigarnik's Sleepless Nights:
   How Unfinished Tasks at the End of the Week Impair Employee Sleep on the Weekend Through
   Rumination." *Journal of Occupational Health Psychology*, 22(2), 225-238.
8. Warm, J. S., Parasuraman, R., & Matthews, G. (2008). "Vigilance Requires Hard Mental Work and
   Is Stressful." *Human Factors*, 50(3), 433-441.
9. Parasuraman, R., & Manzey, D. H. (2010). "Complacency and Bias in Human Use of Automation: An
   Attentional Integration." *Human Factors*, 52(3), 381-410.
10. Raes, A. M. L., Heijltjes, M. G., & Glunk, U. (2011). "The Impact of Top Management Team
    Functioning on Performance." *Human Relations*, 64(10), 1370-1397.
