# Pourquoi une corrélation positive entre exposition et capacité d'adaptation contredit l'hypothèse de double peine : le cas de la vulnérabilité climatique en Côte d'Ivoire

### Media Marcel Bakayoko

Data Scientist & Geospatial AI Specialist | Statistical Engineering | Data Science & GeoAI | Project Management

15 décembre 2026

**Résumé**

L'hypothèse de « double peine » climatique, largement reprise dans les cadres d'analyse de
vulnérabilité type GIEC et ND-GAIN, suppose que les territoires les plus exposés aux chocs
climatiques sont aussi, en général, ceux qui disposent de la plus faible capacité d'adaptation,
créant un effet cumulatif qui aggrave la vulnérabilité finale. Ce document teste directement
cette hypothèse en Côte d'Ivoire à partir d'un indice composite construit sur les 14 districts
DHS, combinant télédétection climatique (CHIRPS, MODIS) et données socio-économiques. Le
résultat empirique contredit l'hypothèse de double peine : la corrélation entre exposition et
capacité d'adaptation est positive (r = +0,463), ce qui signifie que ce n'est pas le cumul
exposition-adaptation qui tire la vulnérabilité territoriale vers le haut, mais principalement la
composante de sensibilité socio-économique (pauvreté, ruralité), une distinction qui change
directement le type d'intervention à privilégier.

## 1. Introduction

Le cadre conceptuel du GIEC décompose la vulnérabilité climatique en trois composantes distinctes
: l'exposition (ce que le territoire subit physiquement, en termes de chocs climatiques), la
sensibilité (sa fragilité socio-économique face à ces chocs), et la capacité d'adaptation (ses
ressources pour y faire face)<sup>1</sup>. Une hypothèse intuitive, souvent présentée comme allant
de soi dans les discours de plaidoyer climatique, est que ces trois composantes s'aggravent
mutuellement dans les mêmes territoires : les zones les plus exposées seraient structurellement
aussi les moins équipées pour s'adapter, parce que l'exposition climatique et le sous-développement
partageraient des causes communes (éloignement, enclavement, pauvreté historique). Cette
hypothèse mérite d'être testée empiriquement avant d'être utilisée pour cibler des interventions,
car elle n'est pas une nécessité logique : rien n'empêche, en théorie, qu'une zone fortement
exposée dispose par ailleurs d'une capacité d'adaptation relativement développée, ou l'inverse.

## 2. Construction d'un indice testable, pas seulement descriptif

Un indice composite a été construit en suivant la décomposition classique en trois composantes.
L'exposition combine la température de surface (MODIS), l'anomalie de précipitations par rapport
à la moyenne 2000-2020 (CHIRPS), et le stress végétal (NDVI inversé). La sensibilité combine le
pourcentage de ménages pauvres et le pourcentage de population rurale (DHS 2021). La capacité
d'adaptation combine le taux d'électrification et la taille du ménage, utilisée comme proxy des
ressources par habitant<sup>2</sup>. Cette construction permet, contrairement à un indice
agrégé unique, de tester la relation entre les composantes plutôt que de seulement classer les
territoires sur un score final.

## 3. Le résultat qui contredit l'hypothèse de double peine

La corrélation calculée entre le score d'exposition et le score de capacité d'adaptation, au
niveau des 14 districts, est de +0,463. C'est le résultat inverse de ce que prédirait
l'hypothèse de double peine : les territoires les plus exposés aux chocs climatiques ne sont pas,
en moyenne, ceux qui disposent de la capacité d'adaptation la plus faible. L'indice de Moran
confirme par ailleurs que la vulnérabilité finale forme bien des clusters géographiques
significatifs (I=0,325, p=0,006), ce qui exclut une explication par pur hasard statistique : le
regroupement territorial de la vulnérabilité est réel, mais il n'est pas porté par le mécanisme
qu'on pourrait intuitivement supposer.

Les districts en tête du classement de vulnérabilité finale (Woroba, indice 1,04 ; Savanes, 0,95 ;
Sassandra-Marahoué, 0,92 ; Denguélé, 0,91) sont les mêmes territoires qui ressortent déjà en tête
des précédents projets de cette série (mortalité infantile, pauvreté, mortalité maternelle). Ce
recoupement systématique suggère que c'est la composante de sensibilité socio-économique
(pauvreté, ruralité), et non la combinaison exposition-adaptation, qui tire la vulnérabilité
climatique finale vers le haut dans ces territoires.

## 4. Pourquoi ce résultat n'est pas une anomalie du découpage administratif

Une explication possible de cette corrélation positive est que l'électrification et les
ressources par habitant, utilisées ici comme proxy de la capacité d'adaptation, dépendent
davantage de l'histoire des investissements en infrastructure que de l'exposition climatique
proprement dite. Un district peut avoir été électrifié pour des raisons économiques ou politiques
sans lien avec son niveau d'exposition aux chocs climatiques, ce qui explique mécaniquement
l'absence de corrélation négative attendue. Cela ne signifie pas que la double peine climatique
n'existe jamais ailleurs : elle est documentée dans certains contextes à l'échelle mondiale, en
particulier quand l'exposition et le sous-développement partagent une cause historique commune
très marquée (zones désertiques reculées, petits États insulaires isolés)<sup>3</sup>. Le résultat
ivoirien rappelle simplement que cette hypothèse doit être vérifiée empiriquement pour chaque
contexte géographique, plutôt que supposée a priori comme une loi générale.

## 5. Pourquoi cette distinction change l'intervention recommandée

Si la vulnérabilité résultait d'un cumul exposition-adaptation, renforcer les infrastructures
d'adaptation (résilience hydrique, diversification agricole) dans les zones les plus exposées
serait la priorité logique. Puisque le résultat empirique montre que c'est la sensibilité
socio-économique qui domine, renforcer uniquement les infrastructures d'adaptation sans traiter
en parallèle la pauvreté structurelle et la ruralité risquerait de ne produire qu'un effet
limité sur la vulnérabilité finale : les mêmes territoires resteraient vulnérables du fait de leur
fragilité socio-économique, même avec une meilleure préparation technique aux chocs climatiques.

## 6. Conseils pratiques pour analyser une hypothèse de double peine

Ces recommandations ciblent le risque de confirmation intuitive non testée identifié ci-dessus.
Leur portée dépasse le cas climatique ivoirien : toute hypothèse de cumul entre deux dimensions
de vulnérabilité mérite le même test de corrélation avant d'être utilisée pour cibler une
politique.

1. **Décomposer l'indice composite en ses composantes avant de l'agréger en score final.** Un
   score unique masque la relation entre ses composantes, qui est souvent l'information la plus
   utile pour cibler une intervention.
2. **Calculer explicitement la corrélation entre exposition et capacité d'adaptation avant de
   présupposer un effet cumulatif.** L'hypothèse de double peine n'est pas une loi universelle,
   elle dépend du contexte local des investissements en infrastructure.
3. **Identifier quelle composante porte réellement le classement final.** Si les territoires en
   tête du classement de vulnérabilité sont aussi ceux en tête des classements de pauvreté et de
   mortalité, la composante socio-économique domine probablement le résultat.
4. **Ne pas calquer une politique d'adaptation technique sur un diagnostic de sensibilité
   socio-économique.** Les deux problèmes appellent des leviers d'action différents
   (infrastructure climatique versus réduction de la pauvreté structurelle).
5. **Vérifier la robustesse du résultat à d'autres découpages géographiques si possible.** Une
   corrélation positive ou négative observée à l'échelle de 14 grandes unités administratives
   peut s'inverser à une échelle plus fine (commune), ce qui mérite d'être testé avant
   généralisation.

## 7. Conclusion

L'hypothèse de double peine climatique, souvent présentée comme une évidence, ne se vérifie pas
systématiquement dans tous les contextes géographiques. En Côte d'Ivoire, la corrélation positive
observée entre exposition et capacité d'adaptation (+0,463) montre que la vulnérabilité
territoriale finale est principalement portée par la sensibilité socio-économique, pas par un
cumul mécanique entre exposition et manque de ressources d'adaptation. Cette distinction,
vérifiable empiriquement à faible coût dès que l'indice composite est décomposé en ses
composantes, devrait précéder tout ciblage d'intervention fondé sur une hypothèse de cumul non
testée.

---

### Remerciements

Je remercie les collègues climatologues et statisticiens spatiaux avec qui j'ai pu confronter
cette lecture méthodologique des données CHIRPS, MODIS et DHS.

### Références

1. Intergovernmental Panel on Climate Change (IPCC). (2014). « Climate Change 2014: Impacts,
   Adaptation, and Vulnerability. » Cambridge University Press.
2. Chen, C., Noble, I., Hellmann, J., Coffee, J., Murillo, M., & Chawla, N. (2015). « University
   of Notre Dame Global Adaptation Index: Country Index Technical Report. » ND-GAIN.
3. Adger, W. N. (2006). « Vulnerability. » *Global Environmental Change*, 16(3), 268-281.
4. Funk, C., et al. (2015). « The Climate Hazards Infrared Precipitation with Stations
   (CHIRPS). » *Scientific Data*, 2, 150066.
5. Institut National de la Statistique (Côte d'Ivoire) & ICF. (2022). « Enquête Démographique et
   de Santé de Côte d'Ivoire 2021 (DHS-8). » Rockville, Maryland, USA.
6. Eakin, H., & Luers, A. L. (2006). « Assessing the Vulnerability of Social-Environmental
   Systems. » *Annual Review of Environment and Resources*, 31, 365-394.
