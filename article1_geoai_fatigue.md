# Pourquoi la cartographie assistée par GeoAI épuise plus que la digitalisation manuelle

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

15 décembre 2026

**Résumé**

Les analystes qui passent de la digitalisation manuelle à la supervision de modèles de
classification automatique (GeoAI, apprentissage profond sur imagerie satellite) rencontrent un
paradoxe similaire à celui observé dans le codage assisté par agents : la carte sort plus vite,
mais la journée laisse l'analyste plus fatigué, pas moins. Le changement tient à la manière dont
les deux types de travail sollicitent l'attention, la récompense et le stress. La digitalisation
manuelle s'installe dans un flux stable à excitation modérée, tandis que la validation de sorties
GeoAI maintient le cerveau dans un mode de supervision où le gain est imprévisible et les
interruptions fréquentes. Ce document combine mon expérience de terrain (cartographie de
plantations, contrôle qualité EUDR) avec la littérature existante en télédétection et en sciences
cognitives pour donner sens à ce schéma ; l'analogie est une hypothèse informée, elle ne se
généralise pas nécessairement à tous les flux de travail.

## 1. Introduction

Deux mécanismes non chimiques comptent avant même d'invoquer la biochimie du cerveau. Premièrement,
valider une classification automatique exige une compréhension sans paternité : reconstruire la
logique d'un modèle pour y détecter une erreur subtile (confusion forêt/agroforesterie, ombre de
nuage prise pour une zone déboisée) demande une charge cognitive plus lourde que de digitaliser
soi-même, parcelle par parcelle, en construisant sa propre carte mentale du terrain au fur et à
mesure. Deuxièmement, l'automatisation retire le « mou » à faible charge du travail : les moments
de digitalisation répétitive (tracer un polygone, vérifier une limite nette) offraient autrefois de
courtes fenêtres de récupération attentionnelle ; les remplacer par un flux continu de
spécification de modèle, révision de sorties et arbitrage laisse moins de place à la décompression.

## 2. Flux versus supervision

La digitalisation manuelle lie l'effort au résultat. L'analyste garde un seul polygone en mémoire
de travail, et chaque sommet placé, chaque limite ajustée, renvoie un résultat petit et prévisible.
L'attention se resserre et l'auto-évaluation s'atténue, ce qui explique pourquoi une bonne session
de digitalisation peut sembler presque méditative<sup>1</sup>.

La supervision de GeoAI inverse ces conditions. L'analyste spécifie les paramètres du modèle
(seuil de confiance, zone d'intérêt, bande spectrale), attend l'inférence, puis audite une sortie
qu'il n'a pas produite lui-même et décide de l'accepter, de la corriger, ou de relancer le modèle
avec d'autres paramètres. Ce travail est évaluatif par nature, donc la surveillance préfrontale
que le flux apaise reste active pour toute la session. Le rôle se rapproche de celui d'un
contrôleur qualité plutôt que d'un cartographe : l'analyste garde le contrôle final sur ce qui est
publié, mais perd le contrôle direct sur l'étape intermédiaire de génération tout en restant
responsable du résultat.

Ce contraste tient surtout pour la cartographie de routine (occupation du sol standard, culture
unique). La digitalisation manuelle casse aussi son propre flux face à des limites ambiguës sur
le terrain, des images floues, ou des zones de transition complexes (lisière forêt/savane), où le
gain est lent et incertain. À l'inverse, une classification automatique sur des paysages
homogènes et bien documentés (grande monoculture, zone urbaine dense) peut se révéler moins
éprouvante avec un modèle GeoAI qu'à la main. Le changement pratique est que l'automatisation
rapproche la cartographie de routine du profil cognitif de l'audit qualité et du débogage.

## 3. La boucle du score de confiance

Un modèle de classification renvoie un score de confiance, et ce score peut produire une
correspondance exacte au terrain, un quasi-correct (90% de la parcelle bien classée, 10%
d'erreur en bordure), ou une erreur franche, sans que l'analyste puisse prédire fiablement
laquelle avant vérification<sup>2</sup>. La qualité du paramétrage (seuil de confiance, choix des
bandes, période d'image) influence les chances, ce qui rend l'exercice partiellement dépendant de
la compétence plutôt que purement aléatoire, mais le gain incertain évoque tout de même un
*schéma de récompense variable* : les neurones dopaminergiques codent l'écart entre la récompense
attendue et reçue<sup>3</sup>. Une classification à 87% d'exactitude globale ressemble à un
quasi-succès : frustrant dans l'instant (il faut quand même vérifier chaque polygone à la marge),
mais poussant l'analyste à se sentir « à un reparamétrage près » du résultat parfait.

Une affirmation voisine, fréquente dans le secteur, veut que relancer indéfiniment un modèle avec
des paramètres légèrement différents épuiserait des réserves de dopamine de base : cette idée ne
repose sur aucune preuve solide. Ce qui est documenté en revanche, c'est que la productivité
perçue dérive souvent de la vitesse mesurée. Dans le secteur de la télédétection appliqué à la
foresterie, la littérature sur l'évaluation de précision rappelle que l'exactitude globale d'une
carte issue de classification automatique surestime quasi systématiquement la fiabilité réelle
tant qu'elle n'est pas corrigée par un échantillonnage de référence indépendant<sup>4</sup>, et un
analyste peut donc se sentir confiant sur une carte dont la précision réelle est significativement
plus faible que celle affichée par le logiciel.

## 4. Le coût du changement de contexte

Le cerveau ne fait pas tourner deux tâches exigeant de l'attention en parallèle ; il bascule de
l'une à l'autre, et chaque bascule a un coût de réorientation mesurable<sup>5</sup>. Les pensées
liées à une tâche inachevée, ce que Leroy (2009) appelle le *résidu attentionnel*, persistent et
dégradent la performance sur la tâche suivante<sup>6</sup>. Faire tourner plusieurs traitements de
classification en parallèle (plusieurs zones, plusieurs capteurs, plusieurs années) multiplie ces
bascules. Comme chaque traitement se termine sur son propre calendrier (temps de calcul variable
selon la taille de la zone, la résolution, la complexité du modèle), chaque fin de traitement est
une interruption que l'analyste n'a pas choisie.

La noradrénaline, principale substance chimique de la vigilance du cerveau, aide à comprendre
pourquoi cela pèse autant. La performance suit une courbe en U inversé : la vigilance aiguise la
concentration jusqu'à un niveau modéré, puis la dégrade au-delà<sup>7</sup>. Travailler sur une
seule zone à la fois tend à maintenir la vigilance de base près de ce pic modéré, où l'attention
se verrouille proprement sur le travail. Jongler entre plusieurs traitements incertains,
notifications de fin de calcul, et alertes de qualité de données pousse la vigilance de base
au-delà de ce pic, faisant basculer le cerveau hors du focus stable vers un état dispersé et
hyper-vigilant qui rend plus difficile de rester ancré sur une seule tâche.

## 5. L'afflux de validation terrain

Les modèles GeoAI réduisent bien davantage le coût de génération d'une carte que le coût de sa
vérification, transformant le contrôle qualité terrain en goulot d'étranglement au niveau de
l'équipe. Vérifier la sortie d'un modèle appliqué par un collègue cumule les mécanismes
précédents : l'analyste n'a ni écrit le code du modèle ni choisi ses paramètres, il porte malgré
tout la responsabilité de validation finale, et chaque lot de polygones à vérifier arrive sur le
calendrier de quelqu'un d'autre comme une interruption non choisie. Parcourir de larges lots de
classifications plausibles mais pas toujours exactes pour y détecter des défauts subtils est
aussi une tâche de vigilance soutenue. La recherche en facteurs humains montre que la vigilance
prolongée n'est pas simplement ennuyeuse : elle consomme des ressources attentionnelles et induit
une charge de travail et un stress mesurables<sup>8</sup>. Une charge de tâches élevée peut aussi
pousser les valideurs vers la complaisance automatique quand la plupart des classifications
générées semblent plausibles<sup>9</sup>.

Dans le secteur de la conformité cacao (EUDR notamment), ce goulot d'étranglement se manifeste
concrètement : plus les outils de détection de déforestation automatique (type Satelligence)
génèrent de polygones à risque, plus l'équipe terrain doit en vérifier le volume croissant sur le
terrain ou par imagerie haute résolution, sans que le temps de vérification humaine ne se réduise
au même rythme que le temps de génération automatique.

## 6. Conseils pratiques

Ces habitudes ciblent les mécanismes ci-dessus. Leur utilité varie selon la personne et le type de
tâche.

1. **Limiter le nombre de traitements parallèles.** Une zone qui a toute votre attention plus un
   traitement en arrière-plan (une zone déjà bien documentée, un contrôle qualité automatique)
   maintient le nombre de bascules bas. Les grands traitements indépendants qui n'ont pas besoin
   de révision avant la fin coûtent peu d'attention pendant qu'ils tournent, mais laissent quand
   même un résidu attentionnel et créent un pic de vérification plus large à la fin.
2. **Vérifier les sorties par lots.** Pour les traitements qui ne bloquent pas sur des
   clarifications, coupez les notifications de fin de calcul et vérifiez les sorties par lots pour
   décider vous-même, pas le modèle, du moment de la bascule.
3. **Fixer une limite de reparamétrages par zone.** Si 2 à 3 ajustements de seuil ou de paramètres
   n'améliorent pas sensiblement la classification, arrêtez de reparamétrer, revenez à
   l'interprétation visuelle manuelle sur cette zone précise. Cela casse la boucle du quasi-succès.
4. **Clôturer les zones en cours.** En changeant de zone ou en fin de journée, notez brièvement où
   en est chaque traitement pour que le travail inachevé n'occupe pas l'attention en continu.
5. **Grouper et borner les validations terrain.** Vérifiez les lots de classifications à valider
   dans une ou deux fenêtres fixes par jour plutôt qu'au fil de l'eau. Côté équipe, gardez les
   lots de polygones à réviser petits et attendez des auteurs qu'ils justifient pourquoi un
   changement est fiable avant de demander une validation humaine.
6. **S'appuyer sur la vérification déterministe.** Des seuils de confiance stricts, des règles de
   cohérence géométrique automatiques (topologie, chevauchement) et des tests de plausibilité
   laissent l'outil attraper les erreurs mécaniques avant l'ouverture du polygone. Chaque règle
   appliquée automatiquement est un contrôle en moins que l'attention doit faire pendant l'audit.
7. **Écrire des spécifications de zone plus claires.** Des contraintes explicites en amont
   (période d'image, résolution minimale, critère d'acceptation de la classe) réduisent la
   variance entre essais de paramétrage. Des zones plus petites et bien délimitées transforment
   des relances ouvertes en diffs plus courts et plus faciles à vérifier.

## 7. Conclusion

Un débit de cartographie plus élevé ne paie que si le jugement nécessaire pour le vérifier reste
soutenable. La cartographie assistée par GeoAI déplace la ressource rare de la vitesse de
digitalisation vers l'attention, faisant de l'hygiène de flux de travail et de la vérification
automatisée des contraintes d'ingénierie à part entière. Les traiter délibérément empêche la
supervision de se transformer en flux ininterrompu d'interruptions.

---

### Remerciements

Je remercie les collègues des équipes SIG et suivi-évaluation avec qui j'ai pu confronter ces
observations de terrain.

### Références

1. Dietrich, A. (2004). « Neurocognitive Mechanisms Underlying the Experience of Flow. »
   *Consciousness and Cognition*, 13(4), 746-761.
2. Green, D. M., & Swets, J. A. (1966). *Signal Detection Theory and Psychophysics*. Wiley.
3. Schultz, W., Dayan, P., & Montague, P. R. (1997). « A Neural Substrate of Prediction and
   Reward. » *Science*, 275(5306), 1593-1599.
4. Olofsson, P., Foody, G. M., Herold, M., Stehman, S. V., Woodcock, C. E., & Wulder, M. A.
   (2014). « Good Practices for Estimating Area and Assessing Accuracy of Land Change. » *Remote
   Sensing of Environment*, 148, 42-57.
5. Rubinstein, J. S., Meyer, D. E., & Evans, J. E. (2001). « Executive Control of Cognitive
   Processes in Task Switching. » *Journal of Experimental Psychology: Human Perception and
   Performance*, 27(4), 763-797.
6. Leroy, S. (2009). « Why Is It So Hard to Do My Work? The Challenge of Attention Residue When
   Switching Between Work Tasks. » *Organizational Behavior and Human Decision Processes*,
   109(2), 168-181.
7. Aston-Jones, G., & Cohen, J. D. (2005). « An Integrative Theory of Locus Coeruleus-
   Norepinephrine Function: Adaptive Gain and Optimal Performance. » *Annual Review of
   Neuroscience*, 28, 403-450.
8. Warm, J. S., Parasuraman, R., & Matthews, G. (2008). « Vigilance Requires Hard Mental Work and
   Is Stressful. » *Human Factors*, 50(3), 433-441.
9. Parasuraman, R., & Manzey, D. H. (2010). « Complacency and Bias in Human Use of Automation: An
   Attentional Integration. » *Human Factors*, 52(3), 381-410.
10. Congalton, R. G. (1991). « A Review of Assessing the Accuracy of Classifications of Remotely
    Sensed Data. » *Remote Sensing of Environment*, 37(1), 35-46.
11. Foody, G. M. (2002). « Status of Land Cover Classification Accuracy Assessment. » *Remote
    Sensing of Environment*, 80(1), 185-201.
