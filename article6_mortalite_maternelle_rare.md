# Pourquoi un modèle bayésien ne peut pas compenser un évènement trop rare : le cas de la mortalité maternelle en Côte d'Ivoire

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

15 décembre 2026

**Résumé**

Les modèles bayésiens hiérarchiques comme le BYM (Besag-York-Mollié) sont souvent présentés comme
une solution générale au problème des petits effectifs en cartographie du risque territorial,
parce qu'ils empruntent de la force statistique aux zones voisines pour stabiliser des
estimations locales fragiles. Ce document utilise une analyse de la mortalité maternelle en Côte
d'Ivoire, estimée par la méthode indirecte des sœurs à partir de 220 décès reconstruits sur
14 districts (3 à 31 décès par district), pour montrer une limite réelle de cet emprunt de
force : au-delà d'un certain seuil de rareté de l'évènement, le lissage bayésien réduit le bruit
sans pouvoir produire une précision suffisante pour détecter un risque protecteur, même quand un
tel risque existe réellement sur le terrain.

## 1. Introduction

La mortalité maternelle est, par construction statistique, un évènement rare même dans une
population de grande taille : elle touche un faible nombre de femmes par rapport au nombre total
de naissances ou de femmes en âge de procréer. Les enquêtes ménages standards, conçues pour
mesurer des indicateurs plus fréquents (mortalité infantile, utilisation de services de santé),
ne collectent généralement pas un échantillon direct suffisant pour produire des estimations
fiables de mortalité maternelle au niveau infranational. C'est pour cette raison que l'Organisation
mondiale de la santé recommande depuis plusieurs décennies la méthode indirecte des sœurs<sup>1</sup>
: chaque femme enquêtée rapporte le statut vital de chacune de ses sœurs adultes, ce qui multiplie
le nombre de « témoins » indirects sans multiplier le coût de l'enquête.

## 2. Reconstruire un évènement rare à partir de témoins indirects

En Côte d'Ivoire (DHS 2021), 14 877 femmes enquêtées ont permis de reconstruire l'historique de
68 284 sœurs, parmi lesquelles 220 décès liés à la grossesse ont été identifiés (pendant la
grossesse, l'accouchement, ou dans les deux mois suivant l'accouchement). Ramené aux 14 districts
DHS, cela donne des effectifs bruts de 3 à 31 décès par district, avec une moyenne de 15,7. Ce
sont de petits nombres, mais pas des zéros : un modèle de comptage reste applicable, à condition
que l'incertitude résultante soit rapportée de façon transparente plutôt que masquée derrière une
estimation ponctuelle rassurante.

## 3. La vérification qui doit précéder le choix du modèle

Avant d'imposer un modèle bayésien spatial, une étape souvent négligée consiste à vérifier si les
effectifs par unité sont suffisants pour que la modélisation ait un sens, et si un modèle de
comptage plus simple (Poisson homogène) serait déjà adapté. Une régression de Poisson
préliminaire sur ces données donne un ratio de dispersion de Pearson de 3,84, nettement supérieur
à 1<sup>2</sup>. Cette surdispersion confirme une variabilité substantiellement plus grande que ce
qu'un processus de Poisson homogène prédirait, ce qui justifie précisément le recours à l'effet
aléatoire non structuré du modèle BYM plutôt qu'à un Poisson simple.

## 4. Ce que le BYM parvient à détecter malgré la rareté

Le modèle BYM identifie 3 districts à excès de risque statistiquement significatif (intervalle de
crédibilité à 95% entièrement au-dessus de 1) : Denguélé (risque relatif 1,87, IC95%[1,26;2,60]),
Bas-Sassandra (risque relatif 1,58, IC95%[1,07;2,19]), Montagnes (risque relatif 1,56,
IC95%[1,06;2,19])<sup>3</sup>. Ce pattern recoupe largement les deux premiers projets de cette
série (mortalité infantile, pauvreté territoriale) concentrés au Nord-Ouest et à l'Ouest, avec
l'ajout ici du Sud-Ouest (Bas-Sassandra), zone rurale à l'accès probablement limité aux structures
de soins obstétricaux.

## 5. Ce que le BYM ne parvient pas à détecter, et pourquoi c'est informatif

Aucun district n'atteint ici la significativité statistique du côté protecteur : il est
impossible d'affirmer avec confiance qu'un district a un risque significativement inférieur à la
moyenne nationale. C'est une conséquence directe de la rareté de l'évènement : les intervalles de
crédibilité restent larges (de 0,53 à 1,34 de largeur selon les districts) même après le lissage
bayésien. Ce résultat n'est pas un échec de la modélisation, mais une limite honnête à reconnaître
: l'Organisation mondiale de la santé elle-même reconnaît que les estimations infranationales de
mortalité maternelle nécessitent généralement le regroupement de plusieurs enquêtes successives
pour gagner en précision<sup>4</sup>. Un modèle bayésien peut réduire le bruit d'échantillonnage,
mais il ne peut pas créer de l'information statistique qui n'existe pas dans les données brutes :
avec seulement 220 évènements répartis sur 14 unités, la limite de résolution du dispositif est
atteinte, quelle que soit la sophistication du modèle utilisé pour l'analyser.

## 6. Une limite supplémentaire sur le dénominateur, pas seulement sur le numérateur

Le ratio calculé ici est un proxy, pas une estimation officielle de l'Organisation mondiale de la
santé ou du groupe inter-agences des Nations Unies pour l'estimation de la mortalité maternelle.
Le dénominateur utilisé (nombre de femmes enquêtées) est une approximation simplifiée du vrai
dénominateur démographique (années-personnes d'exposition des sœurs), qui nécessiterait une
reconstruction de cohorte plus complexe<sup>5</sup>. Ce proxy permet de comparer des disparités
relatives entre districts, pas de produire un chiffre absolu officiel.

## 7. Conseils pratiques pour modéliser un évènement rare au niveau territorial

Ces recommandations ciblent la limite identifiée ci-dessus. Leur portée dépasse le cas de la
mortalité maternelle : tout indicateur de comptage à faible effectif par unité spatiale mérite la
même prudence.

1. **Vérifier la surdispersion avant de choisir entre Poisson simple et modèle hiérarchique.**
   Un ratio de dispersion proche de 1 ne justifie pas la complexité additionnelle d'un BYM.
2. **Rapporter systématiquement la largeur des intervalles de crédibilité, pas seulement les cas
   significatifs.** L'absence de district protecteur significatif est une information aussi
   importante que la présence de districts à risque significatif.
3. **Ne jamais présenter le ratio relatif comme une estimation officielle absolue** quand le
   dénominateur est une approximation, quelle que soit la sophistication de la méthode
   d'estimation du numérateur.
4. **Reconnaître explicitement la limite de résolution du dispositif de collecte**, plutôt que de
   laisser croire qu'un modèle plus sophistiqué pourrait compenser un nombre d'évènements
   structurellement trop faible.
5. **Envisager le regroupement de plusieurs enquêtes successives ou pays voisins** quand la
   précision requise dépasse ce que permet un seul cycle d'enquête national, en suivant les
   recommandations méthodologiques des agences internationales compétentes.

## 8. Conclusion

Le modèle BYM a permis, dans ce cas précis, de détecter 3 districts à excès de risque de
mortalité maternelle statistiquement défendable malgré des effectifs faibles, une performance
réelle du lissage bayésien. Mais il n'a pas permis, et ne pouvait pas permettre, de détecter des
districts à risque significativement protecteur, parce que l'information nécessaire n'existait
simplement pas dans les données brutes disponibles. Distinguer ce que le modèle corrige
(le bruit d'échantillonnage) de ce qu'il ne peut pas créer (de l'information statistique absente)
est une discipline nécessaire pour éviter de sur-interpréter la sophistication méthodologique
comme une garantie de précision.

---

### Remerciements

Je remercie les collègues démographes et statisticiens de la santé avec qui j'ai pu confronter
cette lecture méthodologique des données DHS.

### Références

1. World Health Organization. (2013). « The Sisterhood Method for Estimating Maternal
   Mortality: Guidance Notes for Potential Users. » Geneva: WHO.
2. Cameron, A. C., & Trivedi, P. K. (2013). *Regression Analysis of Count Data* (2nd ed.).
   Cambridge University Press.
3. Besag, J., York, J., & Mollié, A. (1991). « Bayesian Image Restoration, with Two Applications
   in Spatial Statistics. » *Annals of the Institute of Statistical Mathematics*, 43(1), 1-20.
4. World Health Organization, UNICEF, UNFPA, World Bank Group, & United Nations Population
   Division. (2023). « Trends in Maternal Mortality 2000 to 2020. » Geneva: WHO.
5. Graham, W., Brass, W., & Snow, R. W. (1989). « Estimating Maternal Mortality: The Sisterhood
   Method. » *Studies in Family Planning*, 20(3), 125-135.
6. Institut National de la Statistique (Côte d'Ivoire) & ICF. (2022). « Enquête Démographique et
   de Santé de Côte d'Ivoire 2021 (DHS-8). » Rockville, Maryland, USA.
