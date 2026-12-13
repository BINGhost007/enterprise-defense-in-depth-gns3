# M352 & M354 PROJECT

Rapport individuel en français. Le projet contient le fichier maître main.tex, la présentation dans style.tex, les modules de chapitres/, deux schémas TikZ externes dans schemas/ et les extraits PNG dans figures/. Les autres schémas sont intégrés au chapitre correspondant.

## Personnalisation

Le nom Yahya DKIOUAK est défini dans la commande auteur de main.tex. Le rapport conserve les références à Personne 1 et Personne 2 pour identifier les rôles techniques.

## Compilation

Utiliser XeLaTeX avec une distribution TeX Live complète et la famille Lato installée (Regular, Bold et Italic). Les fichiers sont encodés en UTF-8. Conserver les noms de fichiers et leur casse.

Depuis le dossier qui contient main.tex, lancer deux fois la commande suivante pour résoudre le sommaire, les renvois et les positions de la couverture.

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

Le résultat est main.pdf. Avec un éditeur en ligne, sélectionner main.tex comme fichier principal et XeLaTeX comme moteur. La police Lato doit être disponible dans cet environnement.

## Modification du rapport

Chaque ouverture de page utilise la commande page définie dans style.tex. Les figures sont insérées à l’endroit où elles sont analysées. Après une modification importante, vérifier les coupures de pages et les éventuels débordements.

Les repères O0 à O5 identifient les PDF d’origine dans les références. Seules les captures recadrées utilisées dans le rapport sont incluses. Aucun PDF source, historique de conversation, export de configuration ou fichier d’authentification n’est requis pour la compilation.
