# Analyse fonctionnelle

## 1. Approche globale
- Acteur : Client
- Entrée : Une Image
- Besoins : Uploader une image, obtenir la surface à broder par couleur
- Sortie : Quantite de fil, temps et cout de la broderie
- FLux: 
    1) Réception image : upload image
    2) Prétraitement de l'image : nettoyage de l'image
    3) Segmentation par couleur : isoler chaque zone de couleur
    4) Calcul des surfaces : convertir les pixels en surface réelle
    5) Calcul des résultats attendus : connaitre le quantite de fil, temps et cout de la broderie à partir de la surface
    6) Rapport détaillé : présenter les résultats

## 2. Modèle de données
### 2.1 Diagramme de classes UML (format Mermaid)
```mermaid
classDiagram
    class ProjetBroderie {
        +UUID id_projet
        +String nom_projet
        +String chemin_image
        +Float largeur_reelle
        +Float hauteur_reelle
    }

    class ZoneCouleur {
        +UUID id_zone
        +UUID id_projet
        +String code_couleur
        +String nom_couleur
        +Integer nombre_pixels
        +Float surface_calculee
        +Float longueur_fil_estimee
        +Decimal coutEstime
    }

    class Configuration {
        +UUID id_config
        +UUID id_zone
        +String typeFil
        +Float densite_point
    }

    ProjetBroderie "1" --> "1..*" ZoneCouleur : contenir
    ZoneCouleur "1" --> "0..1" Configuration : utiliser

```

### 2.2 Règles métier 
- Le surface doit être strictement positive
- Un image contient au moins une couleur
- Les deux zones de couleur ne peuvent pas avoir le même code couleur
- La somme des surface de toutes les zones doit être égale à la surface totale de l'image
- Toute modification de la configuration doit déclencher un recalcul automatique du champ pour toutes les zones

## 3. Obstacles potentiels et risques
- Qualité/résolution des images => *Solution* : Utiliser un algorithme de mahine learning pour le pretraitement de l'image 
- Mélange de couleurs proches => *Solution* : Permettre à l'utilisateur de fusionner manuellement des zones de couleurs trop proches
- Performances sur images grandes => *Solution* : analyser à resolution réduite, traitement asynchrone, implementation GPU
- Précision du calcul des surfaces => *Solution* : Supprimer le fond, dessiner une échelle sur l’image