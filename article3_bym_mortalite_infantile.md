# Pourquoi le risque relatif bayésien raconte une histoire différente du taux brut : le cas de la mortalité infantile en Côte d'Ivoire

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

15 décembre 2026

**Résumé**

Classer des territoires par taux brut de mortalité infantile est la méthode la plus répandue
dans les rapports de santé publique, et c'est aussi la plus trompeuse dès que les effectifs
diffèrent d'un district à l'autre. Un petit district avec quelques décès de plus par hasard
statistique peut sembler aussi préoccupant qu'un grand district avec un vrai excès de risque
structurel, alors que les deux situations n'appellent pas la même réponse. Ce document présente
une analyse spatiale bayésienne (modèle BYM, Besag-York-Mollié) de la mortalité infantile en
Côte d'Ivoire à partir des données DHS 2021, comparée à trois approches plus simples (ratio
standardisé, régression spatiale autorégressive, modèle à erreur spatiale), pour illustrer
pourquoi la hiérarchie des territoires prioritaires change selon la méthode choisie, et ce que
cela signifie concrètement pour le ciblage des interventions.

## 1. Introduction

Un taux brut de mortalité infantile par district est une simple division : décès avant un an
rapportés aux naissances vivantes. Cette statistique ne distingue pas deux sources de variation
très différentes. La première est le bruit d'échantillonnage : avec un nombre modéré de
naissances observées par district, un taux élevé peut simplement refléter une fluctuation
statistique sans signification territoriale durable. La seconde est un véritable excès de risque
structurel, lié à l'accès aux soins, à l'éducation maternelle, ou à la pauvreté locale, qui
persisterait si l'on observait le même district sur une période plus longue. Un classement brut
mélange les deux sans les distinguer, ce qui peut conduire à cibler une intervention coûteuse sur
un territoire dont le taux élevé n'était qu'un accident statistique, pendant qu'un territoire à
risque structurel plus modéré mais réel reste sous le radar.

## 2. Quatre façons de lire la même donnée

Quatre méthodes ont été appliquées aux mêmes données DHS Côte d'Ivoire 2021 (14 districts,
450 à 1 080 naissances par district) pour comparer leurs conclusions<sup>1</sup>.

Le **ratio standardisé de mortalité** (SMR) divise les décès observés par les décès attendus sous
le taux moyen national, sans aucune correction statistique ou spatiale. C'est l'équivalent du
classement brut, en version normalisée par la structure démographique.

La **régression spatiale autorégressive** (SAR) ajoute une dépendance spatiale directement sur la
variable observée : le taux d'un district est modélisé comme partiellement expliqué par les taux
de ses voisins<sup>2</sup>. Sur ces données, le coefficient de dépendance spatiale est modéré
(rho = 0,345, pseudo-R² = 0,646), ce qui confirme qu'il existe un vrai regroupement géographique
du risque, pas seulement un bruit distribué au hasard sur la carte.

Le **modèle à erreur spatiale** (SEM) place la dépendance spatiale dans le terme d'erreur plutôt
que sur la variable observée elle-même<sup>3</sup>, une fois les covariables incluses (pauvreté
des ménages, absence d'instruction maternelle, ruralité). Le coefficient obtenu est quasi nul
(lambda = -0,035, pseudo-R² = 0,606) : une fois ces trois covariables prises en compte, il ne
reste presque plus de structure spatiale résiduelle à expliquer. Cela signifie concrètement que
le regroupement géographique du risque n'est pas un phénomène de contagion ou de proximité en
tant que tel, mais le reflet du fait que la pauvreté, le manque d'instruction maternelle et la
ruralité sont eux-mêmes géographiquement regroupés.

Le **modèle BYM** (Besag-York-Mollié, 1991) traite les décès comme un processus de comptage
poissonnien et combine un effet spatial structuré (emprunt de force statistique entre districts
voisins) et un effet non structuré propre à chaque district<sup>4</sup>. Contrairement au SMR, il
ne considère pas chaque taux comme une estimation isolée : un district aux effectifs faibles voit
son estimation partiellement « ramenée » vers celle de ses voisins et de la moyenne nationale, ce
qui réduit le risque de fausse alerte due au seul hasard d'échantillonnage.

## 3. Ce que change la correction bayésienne

Sur ce jeu de données précis, les estimations SMR et BYM restent globalement proches, parce que
les effectifs par district sont suffisamment larges (450 à 1 080 naissances) pour que l'emprunt
de force bayésien n'ait qu'un effet limité de lissage. Le taux national brut est de 65,5 pour
1 000 naissances vivantes. Trois districts ressortent avec un excès de risque statistiquement
significatif sous BYM, c'est-à-dire un intervalle de crédibilité à 95% entièrement au-dessus de
1 : Denguélé (RR=1,51, IC95%[1,24;1,80]), Woroba (RR=1,46, IC95%[1,18;1,77]), Montagnes
(RR=1,30, IC95%[1,05;1,58]).

La proximité entre SMR et BYM ici n'est pas une garantie générale. Le lissage bayésien agit
d'autant plus fortement que les effectifs locaux sont faibles : un découpage administratif plus
fin (communes plutôt que districts, ou un pays aux unités spatiales plus petites) ferait
apparaître un écart plus marqué entre un classement brut trompeur et une estimation BYM
corrigée<sup>5</sup>. C'est précisément dans ce régime de données éparses, fréquent dans les
analyses sanitaires infranationales en Afrique de l'Ouest, que la distinction entre bruit et
signal structurel devient la plus critique pour l'allocation des ressources.

## 4. Le piège du classement par intervalle de confiance qui se chevauchent

Une pratique répandue consiste à classer les territoires du pire au meilleur taux et à retenir
les N premiers pour une intervention ciblée, sans vérifier si l'écart entre le premier et le
dixième est statistiquement défendable. Quand les intervalles de crédibilité des districts
voisins dans le classement se chevauchent largement, l'ordre exact du classement est en grande
partie arbitraire et sensible au bruit de l'année d'observation. Le test réellement informatif
n'est pas « quel district a le taux le plus élevé », mais « quels districts ont un intervalle de
crédibilité entièrement au-dessus de 1, et lesquels n'ont qu'un intervalle partiellement
chevauchant ». Dans ce jeu de données, cette distinction réduit une liste de 14 districts classés
à 3 cas réellement défendables statistiquement, les 11 autres n'étant pas distinguables de la
moyenne nationale compte tenu de l'incertitude d'estimation.

## 5. Conseils pratiques pour l'analyse de risque territorial en santé publique

Ces recommandations ciblent les pièges identifiés ci-dessus. Leur pertinence dépend de la taille
des effectifs et du nombre d'unités spatiales disponibles.

1. **Ne jamais classer sur le taux brut seul.** Reporter systématiquement un intervalle de
   confiance ou de crédibilité à côté de chaque taux, et classer sur la limite inférieure de cet
   intervalle plutôt que sur l'estimation ponctuelle.
2. **Vérifier le chevauchement des intervalles avant de fixer un seuil d'intervention.** Si
   l'intervalle du dixième territoire chevauche largement celui du premier, le seuil de
   sélection est arbitraire, pas statistique.
3. **Comparer au moins deux modèles de nature différente.** Un modèle linéaire spatial (SAR/SEM)
   et un modèle de comptage bayésien (BYM) répondent à des questions complémentaires :
   dépendance spatiale brute versus dépendance expliquée par les covariables observées.
4. **Tester si le pattern spatial survit à l'ajout de covariables.** Si le coefficient spatial
   du SEM s'effondre une fois les covariables incluses (comme ici), le vrai levier d'action est
   sur ces covariables (pauvreté, éducation, accès aux soins), pas sur un traitement
   territorial indifférencié.
5. **Documenter la sensibilité du lissage bayésien à la taille des effectifs.** Avec des unités
   spatiales plus petites ou plus nombreuses, signaler explicitement que le BYM corrigera
   davantage le classement brut, et prévoir une relecture du classement final en conséquence.
6. **Ne pas interpréter un intervalle de crédibilité juste en dessous de 1 comme un territoire
   protégé.** L'absence de significativité statistique n'est pas une preuve d'absence de risque,
   simplement une preuve d'incertitude insuffisamment résolue avec les effectifs disponibles.

## 6. Conclusion

Le choix de la méthode statistique n'est pas un détail technique secondaire : il détermine
directement quels territoires reçoivent une attention prioritaire et lesquels restent invisibles.
Sur ce jeu de données, la correction bayésienne réduit une liste de 14 districts en apparence
préoccupants à 3 cas statistiquement défendables, tout en montrant que la majorité du pattern
spatial observé s'explique par des covariables socio-économiques mesurables plutôt que par une
dépendance géographique intrinsèque. Traiter ce choix méthodologique comme une étape à part
entière de l'analyse, documentée et justifiée, évite de confondre un hasard d'échantillonnage
avec une urgence de santé publique.

---

### Remerciements

Je remercie les équipes de suivi-évaluation et de statistique spatiale avec qui j'ai pu confronter
cette lecture méthodologique des données DHS.

### Références

1. Besag, J., York, J., & Mollié, A. (1991). « Bayesian Image Restoration, with Two Applications
   in Spatial Statistics. » *Annals of the Institute of Statistical Mathematics*, 43(1), 1-20.
2. Anselin, L. (1988). *Spatial Econometrics: Methods and Models*. Kluwer Academic Publishers.
3. LeSage, J., & Pace, R. K. (2009). *Introduction to Spatial Econometrics*. CRC Press.
4. Lawson, A. B. (2013). *Bayesian Disease Mapping: Hierarchical Modeling in Spatial
   Epidemiology* (2nd ed.). CRC Press.
5. Clayton, D., & Kaldor, J. (1987). « Empirical Bayes Estimates of Age-Standardized Relative
   Risks for Use in Disease Mapping. » *Biometrics*, 43(3), 671-681.
6. Institut National de la Statistique (Côte d'Ivoire) & ICF. (2022). « Enquête Démographique et
   de Santé de Côte d'Ivoire 2021 (DHS-8). » Rockville, Maryland, USA.
7. Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., & Rubin, D. B. (2013).
   *Bayesian Data Analysis* (3rd ed.). CRC Press.
