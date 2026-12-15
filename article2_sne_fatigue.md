# Pourquoi le suivi-evaluation pilote par tableaux de bord temps reel epuise plus que le suivi de terrain classique

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

15 decembre 2026

**Resume**

Les charges de suivi-evaluation (S&E) qui passent d'un cycle de collecte-analyse-rapport
trimestriel a un pilotage par tableaux de bord alimentes en continu (Kobo, ODK, dashboards Power
BI synchronises en temps reel) rencontrent un paradoxe familier : l'information circule plus vite
et en plus grand volume, mais le charge de projet termine sa journee plus epuise, pas moins. Le
changement tient a la maniere dont les deux modes de travail sollicitent l'attention, la
recompense et le stress. Le suivi classique s'organise en cycles fermes a charge previsible,
tandis que le pilotage temps reel maintient le charge de projet dans un mode de vigilance continue
ou chaque alerte d'anomalie ou chaque indicateur rouge peut survenir a tout moment, sans
calendrier choisi. Ce document combine mon experience de terrain (pilotage SIG de projets
ministeriels, suivi cacao Fairtrade Africa) avec la litterature en gestion de projet et en
sciences cognitives pour donner sens a ce schema ; l'analogie est une hypothese informee, elle ne
se generalise pas necessairement a tous les dispositifs de S&E.

## 1. Introduction

Deux mecanismes non chimiques comptent avant d'invoquer la biochimie du cerveau. Premierement,
interpreter une anomalie remontee automatiquement par un tableau de bord exige une comprehension
sans contexte direct : reconstruire ce qui s'est passe sur le terrain a partir d'un chiffre isole
(un taux de non-reponse qui grimpe, une incoherence GPS) demande une charge cognitive plus lourde
que de le constater soi-meme en visite de terrain, avec tout le contexte environnant deja integre.
Deuxiemement, le pilotage continu retire le "mou" a faible charge du travail de S&E classique : les
fenetres entre deux missions de collecte offraient autrefois une recuperation attentionnelle ; les
remplacer par un flux ininterrompu d'alertes, de validations de donnees et d'arbitrages laisse
moins de place a la decompression.

## 2. Cycle ferme versus vigilance continue

Le suivi-evaluation classique lie l'effort au resultat selon un rythme previsible. Le charge de
projet planifie une collecte, se rend sur le terrain, traite les donnees, produit un rapport a une
echeance connue a l'avance. Chaque etape du cycle renvoie un resultat clos et previsible : la
mission est terminee, le rapport est soumis, le cycle recommence. L'attention se concentre sur une
fenetre de temps definie et l'auto-evaluation diminue entre les cycles, ce qui explique pourquoi un
trimestre de suivi bien planifie peut sembler soutenable malgre la charge de travail reelle<sup>1</sup>.

Le pilotage par tableau de bord temps reel inverse ces conditions. Le charge de projet configure
des seuils d'alerte, attend que les donnees remontent (parfois en continu depuis plusieurs sites
simultanement), puis audite une anomalie qu'il n'a pas observee lui-meme sur le terrain et decide
si elle est reelle, si elle merite une verification complementaire, ou s'il doit mobiliser une
equipe terrain en urgence. Ce travail est evaluatif par nature, donc la surveillance prefrontale
que le cycle ferme laisse se reposer entre deux missions reste active en continu. Le role se
rapproche de celui d'un controleur de risques plutot que d'un enqueteur de terrain : le charge de
projet garde la decision finale sur ce qui declenche une action, mais perd le controle direct sur
le moment ou l'alerte survient tout en restant responsable de la reponse.

Ce contraste tient surtout pour le suivi de routine (indicateurs stables, projet mature). Le
suivi de terrain classique casse aussi son propre rythme face a des zones d'acces difficile, des
enqueteurs non repondants, ou des contextes securitaires degrades, ou le resultat est lent et
incertain. A l'inverse, un dispositif temps reel bien calibre sur un projet stable et deja bien
documente (zone connue, indicateurs stables d'une annee sur l'autre) peut se reveler moins
eprouvant qu'une mission terrain repetee. Le changement pratique est que le pilotage temps reel
rapproche le suivi de routine du profil cognitif de la gestion de crise et du triage d'alertes.

## 2 bis. Supervision imprevisible et alertes

Un dispositif de collecte en continu renvoie une alerte, et cette alerte peut signaler un vrai
probleme terrain, une erreur de saisie sans consequence, ou un artefact de synchronisation, sans
que le charge de projet puisse predire fiablement laquelle avant verification. La qualite du plan
de controle qualite (regles de validation Kobo, verification croisee GPS) influence les chances
de detecter le bon signal, ce qui rend l'exercice partiellement dependant de la conception du
systeme plutot que purement aleatoire, mais le gain incertain evoque tout de meme un *schema de
recompense variable* : les neurones dopaminergiques codent l'ecart entre la recompense attendue
et recue<sup>2</sup>. Une alerte qui s'avere etre un faux positif dans 80% des cas ressemble a un
quasi-succes repete : frustrant dans l'instant (chaque alerte doit quand meme etre verifiee), mais
poussant le charge de projet a rester en veille, "a une alerte pres" du vrai signal.

Une affirmation voisine, frequente dans le secteur du developpement, veut que le passage au temps
reel ameliore mecaniquement et proportionnellement la qualite des decisions prises : cette idee
manque de preuve solide independante de la qualite du plan de controle sous-jacent. Ce qui est
documente en revanche dans la litterature en gestion de l'information, c'est que la perception de
maitrise du projet peut deriver de la densite d'information disponible plutot que de la justesse
des decisions effectivement prises<sup>3</sup> : un charge de projet peut se sentir mieux informe
avec un flux de donnees permanent sans que la qualite de ses arbitrages s'ameliore en proportion.

## 3. Le cout du changement de contexte

Le cerveau ne fait pas tourner deux taches exigeant de l'attention en parallele ; il bascule de
l'une a l'autre, et chaque bascule a un cout de reorientation mesurable<sup>4</sup>. Les pensees
liees a une alerte non resolue, ce que Leroy (2009) appelle le *residu attentionnel*, persistent
et degradent la performance sur la tache suivante<sup>5</sup>. Suivre plusieurs sites ou plusieurs
projets simultanement par tableau de bord multiplie ces bascules. Comme chaque site remonte des
donnees sur son propre calendrier (frequence de synchronisation variable, qualite reseau locale),
chaque alerte est une interruption que le charge de projet n'a pas choisie.

La noradrenaline, principale substance chimique de la vigilance du cerveau, aide a comprendre
pourquoi cela pese autant. La performance suit une courbe en U inverse : la vigilance aiguise la
concentration jusqu'a un niveau modere, puis la degrade au-dela<sup>6</sup>. Superviser un seul
projet a la fois tend a maintenir la vigilance de base pres de ce pic modere. Jongler entre
plusieurs tableaux de bord, notifications d'anomalie, et demandes de verification urgente pousse
la vigilance de base au-dela de ce pic, faisant basculer le cerveau hors du focus stable vers un
etat disperse et hyper-vigilant qui rend plus difficile de rester ancre sur un seul dossier.

Les seuils d'alerte non resolus peuvent aussi deborder au-dela de la journee de travail. Laisser
une anomalie en suspens accroit la rumination affective et degrade la qualite du sommeil<sup>7</sup>,
et comme les systemes de collecte continuent de tourner en arriere-plan, consulter ou verifier une
alerte tard le soir relance la boucle d'anticipation au moment ou l'excitation devrait retomber.

## 4. L'afflux de validation des donnees remontees

Les systemes de collecte en continu reduisent bien davantage le cout de production d'une donnee
que le cout de sa verification, transformant le controle qualite en goulot d'etranglement au
niveau de l'equipe S&E. Verifier une anomalie remontee par un collegue ou un enqueteur cumule les
mecanismes precedents : le charge de projet n'a pas observe la situation terrain lui-meme, il
porte malgre tout la responsabilite de validation finale, et chaque alerte a traiter arrive sur le
calendrier de quelqu'un d'autre comme une interruption non choisie. Parcourir de larges lots
d'indicateurs plausibles mais pas toujours exacts pour y detecter des defauts subtils (doublons,
incoherences de dates, GPS hors zone) est aussi une tache de vigilance soutenue. La recherche en
facteurs humains montre que la vigilance prolongee n'est pas simplement ennuyeuse : elle consomme
des ressources attentionnelles et induit une charge de travail et un stress mesurables<sup>8</sup>.
Une charge de taches elevee peut aussi pousser les valideurs vers la complaisance automatique
quand la plupart des indicateurs remontes semblent coherents<sup>9</sup>.

Dans la gestion de projets de developpement a financement multiple (Banque Mondiale, bailleurs
institutionnels), ce goulot d'etranglement se manifeste concretement : plus les outils de collecte
mobile generent de remontees automatiques, plus l'equipe S&E doit en verifier le volume croissant
avant tout rapportage officiel, sans que le temps de validation humaine ne se reduise au meme
rythme que le temps de collecte automatique.

## 5. Conseils pratiques

Ces habitudes ciblent les mecanismes ci-dessus. Leur utilite varie selon le type de projet et le
niveau de maturite du dispositif de suivi.

1. **Limiter le nombre de tableaux de bord suivis en simultane.** Un projet qui a toute votre
   attention plus un suivi en arriere-plan (un projet stable, deja bien documente) maintient le
   nombre de bascules bas. Les projets matures qui n'ont pas besoin de revision avant une echeance
   fixe coutent peu d'attention en continu, mais laissent quand meme un residu attentionnel et
   creent un pic de verification plus large a l'approche du rapportage.
2. **Verifier les alertes par lots.** Pour les anomalies qui ne bloquent pas une decision urgente,
   coupez les notifications instantanees et verifiez les alertes a heures fixes pour decider
   vous-meme, pas le systeme, du moment de la bascule.
3. **Fixer une limite de verifications par anomalie.** Si 2 a 3 verifications croisees ne
   confirment pas une anomalie comme reelle, classez-la comme bruit statistique documente plutot
   que de continuer a l'investiguer indefiniment. Cela casse la boucle du quasi-signal.
4. **Cloturer les dossiers d'anomalie en cours.** En changeant de projet ou en fin de journee,
   notez brievement l'etat de chaque anomalie en cours de verification pour que le travail
   inacheve n'occupe pas l'attention en continu. Fixez une heure limite de consultation des
   tableaux de bord le soir.
5. **Grouper et borner les validations de donnees.** Verifiez les lots de donnees remontees dans
   une ou deux fenetres fixes par jour plutot qu'en reaction a chaque notification. Cote equipe,
   gardez les lots d'indicateurs a valider petits et attendez des enqueteurs qu'ils documentent
   les ecarts avant transmission.
6. **S'appuyer sur la verification deterministe.** Des regles de validation automatiques fortes
   (plages de valeurs, coherence GPS, controle de doublons dans Kobo/ODK) laissent l'outil
   attraper les erreurs mecaniques avant l'ouverture du dossier. Chaque regle appliquee
   automatiquement est un controle en moins que l'attention doit faire pendant l'audit.
7. **Ecrire des cadres de suivi plus clairs en amont.** Des seuils d'alerte explicites, des
   criteres de declenchement d'escalade, et une matrice de responsabilite documentee des le
   demarrage du projet reduisent la variance d'interpretation entre deux charges de projet face
   a la meme alerte.

## 6. Conclusion

Un flux d'information plus dense ne paie que si le jugement necessaire pour l'interpreter reste
soutenable. Le pilotage de projet par tableau de bord temps reel deplace la ressource rare de la
frequence de collecte vers l'attention, faisant de l'hygiene de flux de travail et de la
verification automatisee des contraintes de gestion de projet a part entiere. Les traiter
deliberement empeche la vigilance continue de se transformer en flux ininterrompu d'interruptions.

---

### Remerciements

Je remercie les collegues des equipes suivi-evaluation et gestion de projet avec qui j'ai pu
confronter ces observations de terrain.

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
