# Pourquoi un cluster spatial statistiquement significatif ne prouve pas ce qu'on croit : le cas de la pauvreté territoriale en Côte d'Ivoire

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

15 décembre 2026

**Résumé**

Détecter un cluster spatial significatif (indice de Moran, classification LISA) est souvent
présenté, à tort, comme la preuve d'un effet de contagion ou de diffusion géographique d'un
phénomène entre territoires voisins. Ce document utilise une analyse de la pauvreté territoriale
en Côte d'Ivoire pour illustrer un piège d'interprétation fréquent : un indice de Moran
significatif (I=0,354, p=0,006) confirme qu'il existe un regroupement géographique non aléatoire,
mais ne dit rien sur son mécanisme sous-jacent. En ajoutant une régression spatiale et en
comparant un modèle à dépendance observée (SAR) à un modèle à dépendance résiduelle (SEM), il
devient possible de trancher si le cluster reflète une vraie diffusion de voisinage ou simplement
des facteurs partagés régionalement, une distinction qui change radicalement la politique
publique à envisager.

## 1. Introduction

L'autocorrélation spatiale globale, mesurée par l'indice de Moran, teste une hypothèse précise :
la valeur d'une variable dans une unité spatiale est-elle corrélée aux valeurs des unités
voisines, plus qu'on ne l'attendrait sous une distribution purement aléatoire sur la carte<sup>1</sup>.
Un indice significatif rejette l'hypothèse d'absence de structure spatiale. Il ne dit en revanche
rien sur l'origine de cette structure. Trois mécanismes très différents peuvent produire
exactement le même indice de Moran élevé : une diffusion réelle entre voisins (un phénomène se
propageant physiquement, par exemple une épidémie ou une migration de main d'œuvre), un choc
commun partagé par une région entière sans aucune interaction de voisinage (un même relief, un
même éloignement du réseau routier principal, une même histoire administrative), ou un simple
artefact du découpage administratif qui agrège des zones déjà homogènes en interne. Confondre ces
trois mécanismes conduit à des politiques publiques très différentes, et souvent mal ciblées si
l'erreur n'est pas corrigée.

## 2. Ce que l'indice de Moran confirme réellement sur la pauvreté ivoirienne

L'analyse de la pauvreté territoriale, mesurée par le quintile de richesse DHS agrégé par
district (14 districts, Côte d'Ivoire 2021), produit un indice de Moran de 0,354, significatif
à p=0,006 sur 999 permutations<sup>2</sup>. La pauvreté n'est donc pas distribuée au hasard sur
la carte : elle forme des concentrations géographiques statistiquement détectables. La
classification locale (LISA) identifie deux clusters significatifs à p<0,05 : un cluster
« Élevé-Élevé » (Montagnes, Woroba) et un cluster « Faible-Faible » (Abidjan), avec un ensemble
plus large mais individuellement moins significatif couvrant le Nord-Ouest, l'Ouest et le
Centre-Ouest en pauvreté élevée, face au Sud-Est en pauvreté faible<sup>3</sup>.

Jusqu'ici, l'analyse ne permet de dire qu'une chose : la pauvreté ivoirienne est spatialement
groupée. Elle ne permet pas encore de dire pourquoi.

## 3. Le test qui tranche : la dépendance survit-elle aux covariables observées ?

La régression spatiale permet de pousser le diagnostic plus loin en comparant deux familles de
modèles qui placent la dépendance spatiale à des endroits différents<sup>4</sup>. Le modèle
autorégressif spatial (SAR) place la dépendance directement sur la variable observée : le taux de
pauvreté d'un district dépend en partie du taux de ses voisins, même après avoir inclus des
covariables explicatives. Le modèle à erreur spatiale (SEM) place la dépendance uniquement dans
ce qui reste inexpliqué une fois les covariables incluses.

Sur ces données, une régression linéaire simple (électrification, ruralité, taille du ménage)
explique déjà 91,5% de la variance (R²=0,915), et les résidus de ce modèle ne montrent plus
d'autocorrélation spatiale significative (indice de Moran des résidus = -0,055, p=0,72). Le
modèle SAR confirme un effet de voisinage direct (rho=0,373, significatif), tandis que le modèle
SEM ne montre aucune amélioration notable par rapport à l'OLS simple (lambda=-0,257,
pseudo-R²=0,915, proche du R² de l'OLS). Autrement dit, une fois l'accès à l'électricité et la
ruralité pris en compte, il ne reste presque aucune structure spatiale résiduelle à expliquer. Le
cluster détecté par l'indice de Moran n'est donc pas principalement un effet de diffusion entre
voisins, mais le reflet du fait que l'accès aux infrastructures et le caractère rural sont
eux-mêmes régionalement regroupés.

## 4. Pourquoi cette distinction change la politique publique recommandée

Si le cluster de pauvreté résultait d'un vrai mécanisme de diffusion de voisinage (migration de
main d'œuvre pauvre, effets d'entraînement économique entre districts adjacents), une
intervention ciblée sur un seul district pourrait avoir des effets d'entraînement positifs sur
ses voisins, justifiant un investissement concentré sur un point d'ancrage régional. Si, comme le
suggèrent ces résultats, le cluster reflète surtout des facteurs partagés (électrification,
ruralité) répartis sur l'ensemble d'une zone, une intervention ponctuelle sur un seul district
n'aura probablement aucun effet d'entraînement mesurable sur ses voisins : chaque district du
cluster a besoin de sa propre amélioration d'accès aux infrastructures, pas d'un effet de
proximité avec un district mieux doté.

## 5. Conseils pratiques pour interpréter un cluster spatial

Ces recommandations ciblent le piège d'interprétation identifié ci-dessus. Leur portée dépasse le
cas de la pauvreté ivoirienne : tout indice de Moran significatif publié sans ce second niveau
d'analyse mérite la même prudence de lecture.

1. **Ne jamais présenter un indice de Moran significatif comme une preuve de diffusion ou de
   contagion géographique sans test complémentaire.** L'indice confirme une structure spatiale,
   pas son mécanisme.
2. **Toujours comparer un modèle SAR à un modèle SEM avec les mêmes covariables.** Si le
   coefficient spatial du SEM s'effondre une fois les covariables incluses alors que le SAR reste
   significatif, cela suggère une vraie dépendance directe entre unités plutôt qu'un simple choc
   partagé.
3. **Vérifier si une régression non spatiale simple explique déjà l'essentiel du pattern.** Si
   les résidus d'un modèle OLS classique ne montrent plus d'autocorrélation spatiale
   significative, le cluster observé au départ est largement un artefact des covariables
   partagées régionalement, pas un phénomène spatial autonome.
4. **Ne pas sur-interpréter les clusters LISA individuellement non significatifs.** Avec un petit
   nombre d'unités spatiales (14 districts ici), seuls quelques clusters atteindront la
   significativité individuelle à p<0,05, même quand le pattern visuel général est net et
   cohérent sur la carte.
5. **Adapter le type d'intervention au mécanisme identifié, pas au cluster visuel seul.** Un
   cluster expliqué par des covariables partagées appelle une intervention distribuée sur chaque
   unité du cluster, pas un investissement concentré misant sur un effet d'entraînement de
   voisinage non démontré.

## 6. Conclusion

Un indice de Moran significatif est un point de départ, pas une conclusion. Dans le cas de la
pauvreté territoriale ivoirienne, il confirme un regroupement géographique réel, mais l'analyse
plus fine (régression spatiale comparée, résidus d'un modèle à covariables) révèle que ce
regroupement est principalement porté par des facteurs partagés régionalement (accès à
l'électricité, ruralité), pas par un mécanisme de diffusion de voisinage autonome. Cette
distinction, souvent ignorée dans les rapports qui s'arrêtent au premier indice de Moran
significatif, détermine directement le type de politique publique susceptible d'être efficace.

---

### Remerciements

Je remercie les collègues économistes et statisticiens spatiaux avec qui j'ai pu confronter cette
lecture méthodologique des données DHS.

### Références

1. Moran, P. A. P. (1950). « Notes on Continuous Stochastic Phenomena. » *Biometrika*, 37(1/2),
   17-23.
2. Anselin, L. (1995). « Local Indicators of Spatial Association: LISA. » *Geographical
   Analysis*, 27(2), 93-115.
3. Institut National de la Statistique (Côte d'Ivoire) & ICF. (2022). « Enquête Démographique et
   de Santé de Côte d'Ivoire 2021 (DHS-8). » Rockville, Maryland, USA.
4. LeSage, J., & Pace, R. K. (2009). *Introduction to Spatial Econometrics*. CRC Press.
5. Anselin, L. (1988). *Spatial Econometrics: Methods and Models*. Kluwer Academic Publishers.
6. Elhorst, J. P. (2010). « Applied Spatial Econometrics: Raising the Bar. » *Spatial Economic
   Analysis*, 5(1), 9-28.
