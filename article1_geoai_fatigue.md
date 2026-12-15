# Pourquoi la cartographie assistee par GeoAI epuise plus que la digitalisation manuelle

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

15 decembre 2026

**Resume**

Les analystes qui passent de la digitalisation manuelle a la supervision de modeles de
classification automatique (GeoAI, deep learning sur imagerie satellite) rencontrent un paradoxe
similaire a celui observe dans le codage assiste par agents : la carte sort plus vite, mais la
journee laisse l'analyste plus fatigue, pas moins. Le changement tient a la maniere dont les deux
types de travail sollicitent l'attention, la recompense et le stress. La digitalisation manuelle
s'installe dans un flux stable a excitation moderee, tandis que la validation de sorties GeoAI
maintient le cerveau dans un mode de supervision ou le gain est imprevisible et les interruptions
frequentes. Ce document combine mon experience de terrain (cartographie de plantations, controle
qualite EUDR) avec la litterature existante en teledetection et en sciences cognitives pour
donner sens a ce schema ; l'analogie est une hypothese informee, elle ne se generalise pas
necessairement a tous les flux de travail.

## 1. Introduction

Deux mecanismes non chimiques comptent avant meme d'invoquer la biochimie du cerveau. Premierement,
valider une classification automatique exige une comprehension sans paternite : reconstruire la
logique d'un modele pour y detecter une erreur subtile (confusion foret/agroforesterie, ombre de
nuage prise pour une zone deboisee) demande une charge cognitive plus lourde que de digitaliser
soi-meme, parcelle par parcelle, en construisant sa propre carte mentale du terrain au fur et a
mesure. Deuxiemement, l'automatisation retire le "mou" a faible charge du travail : les moments de
digitalisation repetitive (tracer un polygone, verifier une limite nette) offraient autrefois de
courtes fenetres de recuperation attentionnelle ; les remplacer par un flux continu de
specification de modele, revision de sorties et arbitrage laisse moins de place a la decompression.

## 2. Flux versus supervision

La digitalisation manuelle lie l'effort au resultat. L'analyste garde un seul polygone en memoire
de travail, et chaque sommet place, chaque limite ajustee, renvoie un resultat petit et previsible.
L'attention se resserre et l'auto-evaluation s'attenue, ce qui explique pourquoi une bonne session
de digitalisation peut sembler presque meditative<sup>1</sup>.

La supervision de GeoAI inverse ces conditions. L'analyste specifie les parametres du modele
(seuil de confiance, zone d'interet, bande spectrale), attend l'inference, puis audite une sortie
qu'il n'a pas produite lui-meme et decide de l'accepter, de la corriger, ou de relancer le modele
avec d'autres parametres. Ce travail est evaluatif par nature, donc la surveillance prefrontale
que le flux apaise reste active pour toute la session. Le role se rapproche de celui d'un
controleur qualite plutot que d'un cartographe : l'analyste garde le controle final sur ce qui est
publie, mais perd le controle direct sur l'etape intermediaire de generation tout en restant
responsable du resultat.

Ce contraste tient surtout pour la cartographie de routine (occupation du sol standard, culture
unique). La digitalisation manuelle casse aussi son propre flux face a des limites ambigues sur
le terrain, des images floues, ou des zones de transition complexes (lisiere foret/savane), ou le
gain est lent et incertain. A l'inverse, une classification automatique sur des paysages
homogenes et bien documentes (grande monoculture, zone urbaine dense) peut se reveler moins
eprouvante avec un modele GeoAI qu'a la main. Le changement pratique est que l'automatisation
rapproche la cartographie de routine du profil cognitif de l'audit qualite et du debogage.

## 3. La boucle du score de confiance

Un modele de classification renvoie un score de confiance, et ce score peut produire une
correspondance exacte au terrain, un quasi-correct (90% de la parcelle bien classee, 10%
d'erreur en bordure), ou une erreur franche, sans que l'analyste puisse predire fiablement
laquelle avant verification<sup>2</sup>. La qualite du prompt (seuil de confiance, choix des
bandes, periode d'image) influence les chances, ce qui rend l'exercice partiellement dependant de
la competence plutot que purement aleatoire, mais le gain incertain evoque tout de meme un
*schema de recompense variable* : les neurones dopaminergiques codent l'ecart entre la recompense
attendue et recue<sup>3</sup>. Une classification a 87% d'exactitude globale ressemble a un
quasi-succes : frustrant dans l'instant (il faut quand meme verifier chaque polygone a la marge),
mais poussant l'analyste a se sentir "a un reparametrage pres" du resultat parfait.

Une affirmation voisine, frequente dans le secteur, veut que relancer indefiniment un modele avec
des parametres legerement differents epuiserait des reserves de dopamine de base : cette idee ne
repose sur aucune preuve solide. Ce qui est documente en revanche, c'est que la productivite
percue derive souvent de la vitesse mesuree. Dans le secteur de la teledetection applique a la
foresterie, la litterature sur l'evaluation de precision rappelle que l'exactitude globale d'une
carte issue de classification automatique surestime quasi systematiquement la fiabilite reelle
tant qu'elle n'est pas corrigee par un echantillonnage de reference independant<sup>4</sup> - un
analyste peut donc se sentir confiant sur une carte dont la precision reelle est significativement
plus faible que celle affichee par le logiciel.

## 4. Le cout du changement de contexte

Le cerveau ne fait pas tourner deux taches exigeant de l'attention en parallele ; il bascule de
l'une a l'autre, et chaque bascule a un cout de reorientation mesurable<sup>5</sup>. Les pensees
liees a une tache inachevee, ce que Leroy (2009) appelle le *residu attentionnel*, persistent et
degradent la performance sur la tache suivante<sup>6</sup>. Faire tourner plusieurs traitements de
classification en parallele (plusieurs zones, plusieurs capteurs, plusieurs annees) multiplie ces
bascules. Comme chaque traitement se termine sur son propre calendrier (temps de calcul variable
selon la taille de la zone, la resolution, la complexite du modele), chaque fin de traitement est
une interruption que l'analyste n'a pas choisie.

La noradrenaline, principale substance chimique de la vigilance du cerveau, aide a comprendre
pourquoi cela pese autant. La performance suit une courbe en U inverse : la vigilance aiguise la
concentration jusqu'a un niveau modere, puis la degrade au-dela<sup>7</sup>. Travailler sur une
seule zone a la fois tend a maintenir la vigilance de base pres de ce pic modere, ou l'attention
se verrouille proprement sur le travail. Jongler entre plusieurs traitements incertains,
notifications de fin de calcul, et alertes de qualite de donnees pousse la vigilance de base
au-dela de ce pic, faisant basculer le cerveau hors du focus stable vers un etat disperse et
hyper-vigilant qui rend plus difficile de rester ancre sur une seule tache.

## 5. L'afflux de validation terrain

Les modeles GeoAI reduisent bien davantage le cout de generation d'une carte que le cout de sa
verification, transformant le controle qualite terrain en goulot d'etranglement au niveau de
l'equipe. Verifier la sortie d'un modele applique par un collegue cumule les mecanismes
precedents : l'analyste n'a ni ecrit le code du modele ni choisi ses parametres, il porte malgre
tout la responsabilite de validation finale, et chaque lot de polygones a verifier arrive sur le
calendrier de quelqu'un d'autre comme une interruption non choisie. Parcourir de larges lots de
classifications plausibles mais pas toujours exactes pour y detecter des defauts subtils est
aussi une tache de vigilance soutenue. La recherche en facteurs humains montre que la vigilance
prolongee n'est pas simplement ennuyeuse : elle consomme des ressources attentionnelles et induit
une charge de travail et un stress mesurables<sup>8</sup>. Une charge de taches elevee peut aussi
pousser les valideurs vers la complaisance automatique quand la plupart des classifications
generees semblent plausibles<sup>9</sup>.

Dans le secteur de la conformite cacao (EUDR notamment), ce goulot d'etranglement se manifeste
concretement : plus les outils de deforestation automatique (type Satelligence) generent de
polygones a risque, plus l'equipe terrain doit en verifier le volume croissant sur le terrain ou
par imagerie haute resolution, sans que le temps de verification humaine ne se reduise au meme
rythme que le temps de generation automatique.

## 6. Conseils pratiques

Ces habitudes ciblent les mecanismes ci-dessus. Leur utilite varie selon la personne et le type de
tache.

1. **Limiter le nombre de traitements paralleles.** Une zone qui a toute votre attention plus un
   traitement en arriere-plan (une zone deja bien documentee, un controle qualite automatique)
   maintient le nombre de bascules bas. Les grands traitements independants qui n'ont pas besoin
   de revision avant la fin coutent peu d'attention pendant qu'ils tournent, mais laissent quand
   meme un residu attentionnel et creent un pic de verification plus large a la fin.
2. **Verifier les sorties par lots.** Pour les traitements qui ne bloquent pas sur des
   clarifications, coupez les notifications de fin de calcul et verifiez les sorties par lots pour
   decider vous-meme, pas le modele, du moment de la bascule.
3. **Fixer une limite de reparametrages par zone.** Si 2 a 3 ajustements de seuil ou de parametres
   ne ameliorent pas sensiblement la classification, arretez de reparametrer, revenez a
   l'interpretation visuelle manuelle sur cette zone precise. Cela casse la boucle du quasi-succes.
4. **Cloturer les zones en cours.** En changeant de zone ou en fin de journee, notez brievement ou
   en est chaque traitement pour que le travail inacheve n'occupe pas l'attention en continu.
5. **Grouper et borner les validations terrain.** Verifiez les lots de classifications a valider
   dans une ou deux fenetres fixes par jour plutot qu'au fil de l'eau. Cote equipe, gardez les
   lots de polygones a reviser petits et attendez des auteurs qu'ils justifient pourquoi un
   changement est fiable avant de demander une validation humaine.
6. **S'appuyer sur la verification deterministe.** Des seuils de confiance stricts, des regles de
   coherence geometrique automatiques (topologie, chevauchement) et des tests de plausibilite
   laissent l'outil attraper les erreurs mecaniques avant l'ouverture du polygone. Chaque regle
   appliquee automatiquement est un controle en moins que l'attention doit faire pendant l'audit.
7. **Ecrire des specifications de zone plus claires.** Des contraintes explicites en amont (periode
   d'image, resolution minimale, critere d'acceptation de la classe) reduisent la variance entre
   essais de parametrage. Des zones plus petites et bien delimitees transforment des relances
   ouvertes en diffs plus courts et plus faciles a verifier.

## 7. Conclusion

Un debit de cartographie plus eleve ne paie que si le jugement necessaire pour le verifier reste
soutenable. La cartographie assistee par GeoAI deplace la ressource rare de la vitesse de
digitalisation vers l'attention, faisant de l'hygiene de flux de travail et de la verification
automatisee des contraintes d'ingenierie a part entiere. Les traiter deliberement empeche la
supervision de se transformer en flux ininterrompu d'interruptions.

---

### Remerciements

Je remercie les collegues des equipes SIG et suivi-evaluation avec qui j'ai pu confronter ces
observations de terrain.

### References

1. Dietrich, A. (2004). "Neurocognitive Mechanisms Underlying the Experience of Flow."
   *Consciousness and Cognition*, 13(4), 746-761.
2. Green, D. M., & Swets, J. A. (1966). *Signal Detection Theory and Psychophysics*. Wiley.
3. Schultz, W., Dayan, P., & Montague, P. R. (1997). "A Neural Substrate of Prediction and
   Reward." *Science*, 275(5306), 1593-1599.
4. Olofsson, P., Foody, G. M., Herold, M., Stehman, S. V., Woodcock, C. E., & Wulder, M. A.
   (2014). "Good Practices for Estimating Area and Assessing Accuracy of Land Change." *Remote
   Sensing of Environment*, 148, 42-57.
5. Rubinstein, J. S., Meyer, D. E., & Evans, J. E. (2001). "Executive Control of Cognitive
   Processes in Task Switching." *Journal of Experimental Psychology: Human Perception and
   Performance*, 27(4), 763-797.
6. Leroy, S. (2009). "Why Is It So Hard to Do My Work? The Challenge of Attention Residue When
   Switching Between Work Tasks." *Organizational Behavior and Human Decision Processes*,
   109(2), 168-181.
7. Aston-Jones, G., & Cohen, J. D. (2005). "An Integrative Theory of Locus Coeruleus-
   Norepinephrine Function: Adaptive Gain and Optimal Performance." *Annual Review of
   Neuroscience*, 28, 403-450.
8. Warm, J. S., Parasuraman, R., & Matthews, G. (2008). "Vigilance Requires Hard Mental Work and
   Is Stressful." *Human Factors*, 50(3), 433-441.
9. Parasuraman, R., & Manzey, D. H. (2010). "Complacency and Bias in Human Use of Automation: An
   Attentional Integration." *Human Factors*, 52(3), 381-410.
10. Congalton, R. G. (1991). "A Review of Assessing the Accuracy of Classifications of Remotely
    Sensed Data." *Remote Sensing of Environment*, 37(1), 35-46.
11. Foody, G. M. (2002). "Status of Land Cover Classification Accuracy Assessment." *Remote
    Sensing of Environment*, 80(1), 185-201.
