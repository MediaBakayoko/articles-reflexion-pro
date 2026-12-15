# Pourquoi un indicateur auto-déclaré peut rester un mauvais proxy même quand il est statistiquement significatif : le cas du paludisme en Côte d'Ivoire

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

15 décembre 2026

**Résumé**

Faute de tests biologiques disponibles (goutte épaisse, test de diagnostic rapide), la fièvre
auto-déclarée dans les enquêtes ménages est souvent utilisée comme indicateur de substitution du
paludisme dans les analyses de santé publique en Afrique subsaharienne. Ce document rapporte un
test empirique direct de cette pratique en Côte d'Ivoire, en comparant la prévalence de fièvre
déclarée par les ménages (DHS 2021) à la prévalence parasitaire réelle de *Plasmodium falciparum*
estimée par géostatistique bayésienne (Malaria Atlas Project). La corrélation obtenue est
négative et faible (r = -0,265) : la fièvre déclarée ne suit pas la carte réelle du paludisme,
et c'est précisément cette faiblesse chiffrée, et non un chiffre de prévalence flatteur, qui
constitue le résultat le plus utile du projet.

## 1. Introduction

Un indicateur de substitution (proxy) est accepté dans une analyse quand la mesure directe est
indisponible, trop coûteuse, ou logistiquement impossible à collecter. Le raisonnement implicite
est que le proxy, même imparfait, reste corrélé à la quantité d'intérêt, et que l'erreur
introduite est un bruit acceptable plutôt qu'un biais structurel. Ce raisonnement n'est
pratiquement jamais vérifié empiriquement avant d'être appliqué, en particulier quand aucune des
deux mesures (proxy et vérité de terrain) n'est disponible pour la même zone et la même période.
La Côte d'Ivoire offre une occasion rare de faire ce test directement : deux sources
indépendantes, l'une déclarative (DHS), l'autre modélisée à partir de données parasitologiques
(Malaria Atlas Project), couvrent la même géographie et la même période récente.

## 2. Deux mesures du même phénomène, deux méthodes radicalement différentes

La prévalence de *Plasmodium falciparum* (PfPR) du Malaria Atlas Project est estimée par un
modèle géostatistique bayésien combinant des milliers de points d'enquête parasitologique
historiques, des covariables environnementales (température, précipitations, végétation), et
une interpolation spatiale continue<sup>1</sup>. C'est une mesure indirecte elle aussi, mais
ancrée sur un test biologique réel à sa source.

La prévalence de fièvre déclarée provient de l'enquête démographique et de santé (DHS Côte
d'Ivoire 2021) : les mères rapportent si leur enfant a eu de la fièvre dans les deux semaines
précédant l'enquête. Aucun test biologique n'accompagne cette déclaration dans le module utilisé
ici<sup>2</sup>. La fièvre est un symptôme non spécifique, partagé par de nombreuses pathologies
infectieuses (infections respiratoires, gastro-entérites, dentition chez le jeune enfant), ce qui
constitue une source de confusion documentée de longue date dans la littérature
épidémiologique<sup>3</sup>.

## 3. Le résultat qui invalide l'hypothèse de proxy acceptable

La corrélation calculée entre les deux mesures, au niveau des 14 districts DHS, est de -0,265.
Ce chiffre a deux implications distinctes qu'il faut séparer soigneusement. D'abord, le signe :
une corrélation négative signifie que les districts où la fièvre est le plus souvent rapportée
ne sont pas ceux où la prévalence parasitaire réelle est la plus élevée, l'inverse de ce
qu'un bon proxy devrait produire. Ensuite, l'intensité : même en valeur absolue, -0,265 reste une
corrélation faible, loin du seuil auquel on accepterait généralement un proxy comme substitut
raisonnable d'une mesure directe<sup>4</sup>.

Ce résultat n'invalide pas la fièvre comme symptôme clinique individuellement informatif : un
clinicien face à un enfant fébrile dans une zone de forte transmission a raison de suspecter le
paludisme. Ce qu'il invalide, c'est l'agrégation territoriale de la fièvre déclarée comme
indicateur de classement des zones à risque, l'usage précis pour lequel ce proxy est le plus
souvent mobilisé dans les analyses géographiques de santé publique faute de données
biologiques.

## 4. Pourquoi ce résultat n'est pas une surprise si l'on regarde la géographie

Le paludisme et la fièvre déclarée suivent deux géographies distinctes en Côte d'Ivoire. Le
hotspot de prévalence parasitaire est central (Vallée du Bandama à 66%, Lacs à 51%), tandis que
le Nord et le Sud sont relativement épargnés (Denguélé 26%, Abidjan 26%). Cette géographie
diffère de celle des deux premiers projets de cette série (mortalité infantile et pauvreté
territoriale), tous deux concentrés au Nord-Ouest. Le paludisme suit sa propre écologie
(température, humidité, habitats larvaires), distincte des déterminants socio-économiques qui
structurent la pauvreté ou l'accès aux soins maternels. Un territoire pauvre et mal desservi en
soins de santé peut très bien se trouver hors de la zone de transmission parasitaire intense, et
inversement. La fièvre déclarée, elle, capte probablement un mélange de morbidité générale
(infections diverses, accès aux soins, perception parentale du symptôme) qui suit davantage la
géographie de la pauvreté que celle du paludisme proprement dit, ce qui pourrait expliquer la
corrélation négative observée plutôt qu'une simple absence de lien.

## 5. Conseils pratiques pour l'usage de proxys en santé publique spatiale

Ces recommandations ciblent le risque identifié ci-dessus. Leur portée dépasse le seul cas du
paludisme : tout indicateur déclaratif agrégé territorialement mérite le même test avant d'être
utilisé pour cibler une intervention.

1. **Tester la corrélation du proxy avant de l'utiliser, pas après.** Si une mesure de référence
   indépendante existe pour une partie du territoire ou une période antérieure, calculer la
   corrélation empirique avant de bâtir une analyse entière sur le proxy.
2. **Ne jamais supposer qu'un proxy largement utilisé dans la littérature est validé pour le
   contexte local.** La validité d'un proxy dépend de la prévalence d'autres causes du symptôme
   dans la population étudiée, qui varie selon le contexte épidémiologique local.
3. **Documenter explicitement l'absence de test biologique comme une limite, pas un détail
   technique.** Signaler clairement dans tout rapport que l'indicateur utilisé est déclaratif et
   non biologique, avec le niveau de corrélation connu si disponible.
4. **Préférer une mesure modélisée géostatistique à une mesure déclarative quand les deux sont
   disponibles**, même si la mesure modélisée est elle-même indirecte : elle est généralement
   ancrée sur des données biologiques à sa source, contrairement à une déclaration symptomatique.
5. **Traiter un résultat négatif comme un résultat scientifique à part entière.** Un proxy
   invalidé empiriquement, documenté avec rigueur, a davantage de valeur pour la communauté que
   l'absence de vérification ou l'usage silencieux d'un proxy non testé.

## 6. Conclusion

La disponibilité d'un indicateur n'est pas une preuve de sa validité pour l'usage auquel il est
destiné. Dans ce cas précis, la fièvre auto-déclarée, largement utilisée par défaut dans les
analyses de paludisme en l'absence de tests biologiques, s'avère être un proxy faible et même
orienté dans la mauvaise direction par rapport à la prévalence parasitaire réelle. Ce résultat ne
discrédite pas la démarche d'utiliser des données d'enquête ménages en santé publique spatiale,
mais rappelle qu'un test de validation empirique du proxy devrait précéder, et non suivre, son
adoption dans une analyse de ciblage territorial.

---

### Remerciements

Je remercie les collègues épidémiologistes et statisticiens spatiaux avec qui j'ai pu confronter
cette lecture méthodologique des données DHS et Malaria Atlas Project.

### Références

1. Weiss, D. J., et al. (2019). « Mapping the Global Prevalence, Incidence, and Mortality of
   Plasmodium falciparum, 2000-17: A Spatial and Temporal Modelling Study. » *The Lancet*,
   394(10195), 322-331.
2. Institut National de la Statistique (Côte d'Ivoire) & ICF. (2022). « Enquête Démographique et
   de Santé de Côte d'Ivoire 2021 (DHS-8). » Rockville, Maryland, USA.
3. Chandramohan, D., Jaffar, S., & Greenwood, B. (2002). « Use of Clinical Algorithms for
   Diagnosing Malaria. » *Tropical Medicine & International Health*, 7(1), 45-52.
4. Cohen, J. (1988). *Statistical Power Analysis for the Behavioral Sciences* (2nd ed.).
   Lawrence Erlbaum Associates.
5. Funk, C., et al. (2015). « The Climate Hazards Infrared Precipitation with Stations
   (CHIRPS). » *Scientific Data*, 2, 150066.
6. D'Acremont, V., Lengeler, C., & Genton, B. (2010). « Reducing Presumptive Treatment of
   Malaria in Children and Adults in Urban Settings: A Multi-Site Study. » *Malaria Journal*, 10,
   107.
