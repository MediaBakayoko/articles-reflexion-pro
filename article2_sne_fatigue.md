# Pourquoi le suivi-évaluation piloté par tableaux de bord temps réel épuise plus que le suivi de terrain classique

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

15 décembre 2026

**Résumé**

Les charges de suivi-évaluation (S&E) qui passent d'un cycle de collecte-analyse-rapport
trimestriel à un pilotage par tableaux de bord alimentés en continu (Kobo, ODK, tableaux de bord
Power BI synchronisés en temps réel) rencontrent un paradoxe familier : l'information circule plus
vite et en plus grand volume, mais le chargé de projet termine sa journée plus épuisé, pas moins.
Le changement tient à la manière dont les deux modes de travail sollicitent l'attention, la
récompense et le stress. Le suivi classique s'organise en cycles fermés à charge prévisible,
tandis que le pilotage temps réel maintient le chargé de projet dans un mode de vigilance continue
où chaque alerte d'anomalie ou chaque indicateur rouge peut survenir à tout moment, sans
calendrier choisi. Ce document combine mon expérience de terrain (pilotage SIG de projets
ministériels, suivi cacao Fairtrade Africa) avec la littérature en gestion de projet et en
sciences cognitives pour donner sens à ce schéma ; l'analogie est une hypothèse informée, elle ne
se généralise pas nécessairement à tous les dispositifs de S&E.

## 1. Introduction

Deux mécanismes non chimiques comptent avant d'invoquer la biochimie du cerveau. Premièrement,
interpréter une anomalie remontée automatiquement par un tableau de bord exige une compréhension
sans contexte direct : reconstruire ce qui s'est passé sur le terrain à partir d'un chiffre isolé
(un taux de non-réponse qui grimpe, une incohérence GPS) demande une charge cognitive plus lourde
que de le constater soi-même en visite de terrain, avec tout le contexte environnant déjà intégré.
Deuxièmement, le pilotage continu retire le « mou » à faible charge du travail de S&E classique :
les fenêtres entre deux missions de collecte offraient autrefois une récupération attentionnelle ;
les remplacer par un flux ininterrompu d'alertes, de validations de données et d'arbitrages
laisse moins de place à la décompression.

## 2. Cycle fermé versus vigilance continue

Le suivi-évaluation classique lie l'effort au résultat selon un rythme prévisible. Le chargé de
projet planifie une collecte, se rend sur le terrain, traite les données, produit un rapport à une
échéance connue à l'avance. Chaque étape du cycle renvoie un résultat clos et prévisible : la
mission est terminée, le rapport est soumis, le cycle recommence. L'attention se concentre sur une
fenêtre de temps définie et l'auto-évaluation diminue entre les cycles, ce qui explique pourquoi un
trimestre de suivi bien planifié peut sembler soutenable malgré la charge de travail
réelle<sup>1</sup>.

Le pilotage par tableau de bord temps réel inverse ces conditions. Le chargé de projet configure
des seuils d'alerte, attend que les données remontent (parfois en continu depuis plusieurs sites
simultanément), puis audite une anomalie qu'il n'a pas observée lui-même sur le terrain et décide
si elle est réelle, si elle mérite une vérification complémentaire, ou s'il doit mobiliser une
équipe terrain en urgence. Ce travail est évaluatif par nature, donc la surveillance préfrontale
que le cycle fermé laisse se reposer entre deux missions reste active en continu. Le rôle se
rapproche de celui d'un contrôleur de risques plutôt que d'un enquêteur de terrain : le chargé de
projet garde la décision finale sur ce qui déclenche une action, mais perd le contrôle direct sur
le moment où l'alerte survient tout en restant responsable de la réponse.

Ce contraste tient surtout pour le suivi de routine (indicateurs stables, projet mature). Le
suivi de terrain classique casse aussi son propre rythme face à des zones d'accès difficile, des
enquêteurs non répondants, ou des contextes sécuritaires dégradés, où le résultat est lent et
incertain. À l'inverse, un dispositif temps réel bien calibré sur un projet stable et déjà bien
documenté (zone connue, indicateurs stables d'une année sur l'autre) peut se révéler moins
éprouvant qu'une mission terrain répétée. Le changement pratique est que le pilotage temps réel
rapproche le suivi de routine du profil cognitif de la gestion de crise et du triage d'alertes.

## 3. La boucle des alertes imprévisibles

Un dispositif de collecte en continu renvoie une alerte, et cette alerte peut signaler un vrai
problème terrain, une erreur de saisie sans conséquence, ou un artefact de synchronisation, sans
que le chargé de projet puisse prédire fiablement laquelle avant vérification. La qualité du plan
de contrôle qualité (règles de validation Kobo, vérification croisée GPS) influence les chances de
détecter le bon signal, ce qui rend l'exercice partiellement dépendant de la conception du système
plutôt que purement aléatoire, mais le gain incertain évoque tout de même un *schéma de récompense
variable* : les neurones dopaminergiques codent l'écart entre la récompense attendue et
reçue<sup>2</sup>. Une alerte qui s'avère être un faux positif dans 80% des cas ressemble à un
quasi-succès répété : frustrant dans l'instant (chaque alerte doit quand même être vérifiée), mais
poussant le chargé de projet à rester en veille, « à une alerte près » du vrai signal.

Une affirmation voisine, fréquente dans le secteur du développement, veut que le passage au temps
réel améliore mécaniquement et proportionnellement la qualité des décisions prises : cette idée
manque de preuve solide indépendante de la qualité du plan de contrôle sous-jacent. Ce qui est
documenté en revanche dans la littérature en gestion de l'information, c'est que la perception de
maîtrise du projet peut dériver de la densité d'information disponible plutôt que de la justesse
des décisions effectivement prises<sup>3</sup> : un chargé de projet peut se sentir mieux informé
avec un flux de données permanent sans que la qualité de ses arbitrages s'améliore en proportion.

## 4. Le coût du changement de contexte

Le cerveau ne fait pas tourner deux tâches exigeant de l'attention en parallèle ; il bascule de
l'une à l'autre, et chaque bascule a un coût de réorientation mesurable<sup>4</sup>. Les pensées
liées à une alerte non résolue, ce que Leroy (2009) appelle le *résidu attentionnel*, persistent
et dégradent la performance sur la tâche suivante<sup>5</sup>. Suivre plusieurs sites ou plusieurs
projets simultanément par tableau de bord multiplie ces bascules. Comme chaque site remonte des
données sur son propre calendrier (fréquence de synchronisation variable, qualité réseau locale),
chaque alerte est une interruption que le chargé de projet n'a pas choisie.

La noradrénaline, principale substance chimique de la vigilance du cerveau, aide à comprendre
pourquoi cela pèse autant. La performance suit une courbe en U inversé : la vigilance aiguise la
concentration jusqu'à un niveau modéré, puis la dégrade au-delà<sup>6</sup>. Superviser un seul
projet à la fois tend à maintenir la vigilance de base près de ce pic modéré. Jongler entre
plusieurs tableaux de bord, notifications d'anomalie, et demandes de vérification urgente pousse
la vigilance de base au-delà de ce pic, faisant basculer le cerveau hors du focus stable vers un
état dispersé et hyper-vigilant qui rend plus difficile de rester ancré sur un seul dossier.

Les seuils d'alerte non résolus peuvent aussi déborder au-delà de la journée de travail. Laisser
une anomalie en suspens accroît la rumination affective et dégrade la qualité du
sommeil<sup>7</sup>, et comme les systèmes de collecte continuent de tourner en arrière-plan,
consulter ou vérifier une alerte tard le soir relance la boucle d'anticipation au moment où
l'excitation devrait retomber.

## 5. L'afflux de validation des données remontées

Les systèmes de collecte en continu réduisent bien davantage le coût de production d'une donnée
que le coût de sa vérification, transformant le contrôle qualité en goulot d'étranglement au
niveau de l'équipe S&E. Vérifier une anomalie remontée par un collègue ou un enquêteur cumule les
mécanismes précédents : le chargé de projet n'a pas observé la situation terrain lui-même, il
porte malgré tout la responsabilité de validation finale, et chaque alerte à traiter arrive sur le
calendrier de quelqu'un d'autre comme une interruption non choisie. Parcourir de larges lots
d'indicateurs plausibles mais pas toujours exacts pour y détecter des défauts subtils (doublons,
incohérences de dates, GPS hors zone) est aussi une tâche de vigilance soutenue. La recherche en
facteurs humains montre que la vigilance prolongée n'est pas simplement ennuyeuse : elle consomme
des ressources attentionnelles et induit une charge de travail et un stress
mesurables<sup>8</sup>. Une charge de tâches élevée peut aussi pousser les valideurs vers la
complaisance automatique quand la plupart des indicateurs remontés semblent cohérents<sup>9</sup>.

Dans la gestion de projets de développement à financement multiple (Banque Mondiale, bailleurs
institutionnels), ce goulot d'étranglement se manifeste concrètement : plus les outils de collecte
mobile génèrent de remontées automatiques, plus l'équipe S&E doit en vérifier le volume croissant
avant tout rapportage officiel, sans que le temps de validation humaine ne se réduise au même
rythme que le temps de collecte automatique.

## 6. Conseils pratiques

Ces habitudes ciblent les mécanismes ci-dessus. Leur utilité varie selon le type de projet et le
niveau de maturité du dispositif de suivi.

1. **Limiter le nombre de tableaux de bord suivis en simultané.** Un projet qui a toute votre
   attention plus un suivi en arrière-plan (un projet stable, déjà bien documenté) maintient le
   nombre de bascules bas. Les projets matures qui n'ont pas besoin de révision avant une échéance
   fixe coûtent peu d'attention en continu, mais laissent quand même un résidu attentionnel et
   créent un pic de vérification plus large à l'approche du rapportage.
2. **Vérifier les alertes par lots.** Pour les anomalies qui ne bloquent pas une décision urgente,
   coupez les notifications instantanées et vérifiez les alertes à heures fixes pour décider
   vous-même, pas le système, du moment de la bascule.
3. **Fixer une limite de vérifications par anomalie.** Si 2 à 3 vérifications croisées ne
   confirment pas une anomalie comme réelle, classez-la comme bruit statistique documenté plutôt
   que de continuer à l'investiguer indéfiniment. Cela casse la boucle du quasi-signal.
4. **Clôturer les dossiers d'anomalie en cours.** En changeant de projet ou en fin de journée,
   notez brièvement l'état de chaque anomalie en cours de vérification pour que le travail
   inachevé n'occupe pas l'attention en continu. Fixez une heure limite de consultation des
   tableaux de bord le soir.
5. **Grouper et borner les validations de données.** Vérifiez les lots de données remontées dans
   une ou deux fenêtres fixes par jour plutôt qu'en réaction à chaque notification. Côté équipe,
   gardez les lots d'indicateurs à valider petits et attendez des enquêteurs qu'ils documentent
   les écarts avant transmission.
6. **S'appuyer sur la vérification déterministe.** Des règles de validation automatiques fortes
   (plages de valeurs, cohérence GPS, contrôle de doublons dans Kobo/ODK) laissent l'outil
   attraper les erreurs mécaniques avant l'ouverture du dossier. Chaque règle appliquée
   automatiquement est un contrôle en moins que l'attention doit faire pendant l'audit.
7. **Écrire des cadres de suivi plus clairs en amont.** Des seuils d'alerte explicites, des
   critères de déclenchement d'escalade, et une matrice de responsabilité documentée dès le
   démarrage du projet réduisent la variance d'interprétation entre deux chargés de projet face
   à la même alerte.

## 7. Conclusion

Un flux d'information plus dense ne paie que si le jugement nécessaire pour l'interpréter reste
soutenable. Le pilotage de projet par tableau de bord temps réel déplace la ressource rare de la
fréquence de collecte vers l'attention, faisant de l'hygiène de flux de travail et de la
vérification automatisée des contraintes de gestion de projet à part entière. Les traiter
délibérément empêche la vigilance continue de se transformer en flux ininterrompu
d'interruptions.

---

### Remerciements

Je remercie les collègues des équipes suivi-évaluation et gestion de projet avec qui j'ai pu
confronter ces observations de terrain.

### Références

1. Dietrich, A. (2004). « Neurocognitive Mechanisms Underlying the Experience of Flow. »
   *Consciousness and Cognition*, 13(4), 746-761.
2. Schultz, W., Dayan, P., & Montague, P. R. (1997). « A Neural Substrate of Prediction and
   Reward. » *Science*, 275(5306), 1593-1599.
3. Mark, G., Gudith, D., & Klocke, U. (2008). « The Cost of Interrupted Work: More Speed and
   Stress. » *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI
   '08)*, 107-110.
4. Rubinstein, J. S., Meyer, D. E., & Evans, J. E. (2001). « Executive Control of Cognitive
   Processes in Task Switching. » *Journal of Experimental Psychology: Human Perception and
   Performance*, 27(4), 763-797.
5. Leroy, S. (2009). « Why Is It So Hard to Do My Work? The Challenge of Attention Residue When
   Switching Between Work Tasks. » *Organizational Behavior and Human Decision Processes*,
   109(2), 168-181.
6. Aston-Jones, G., & Cohen, J. D. (2005). « An Integrative Theory of Locus Coeruleus-
   Norepinephrine Function: Adaptive Gain and Optimal Performance. » *Annual Review of
   Neuroscience*, 28, 403-450.
7. Syrek, C. J., Weigelt, O., Peifer, C., & Antoni, C. H. (2017). « Zeigarnik's Sleepless Nights:
   How Unfinished Tasks at the End of the Week Impair Employee Sleep on the Weekend Through
   Rumination. » *Journal of Occupational Health Psychology*, 22(2), 225-238.
8. Warm, J. S., Parasuraman, R., & Matthews, G. (2008). « Vigilance Requires Hard Mental Work and
   Is Stressful. » *Human Factors*, 50(3), 433-441.
9. Parasuraman, R., & Manzey, D. H. (2010). « Complacency and Bias in Human Use of Automation: An
   Attentional Integration. » *Human Factors*, 52(3), 381-410.
10. Raes, A. M. L., Heijltjes, M. G., & Glunk, U. (2011). « The Impact of Top Management Team
    Functioning on Performance. » *Human Relations*, 64(10), 1370-1397.
