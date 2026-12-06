# outils/

Le mode gratuit de l'outil. **Tu n'as rien à faire ici** : Claude lance ce script tout seul quand le connecteur TradingView n'est pas branché.

| Fichier | À quoi il sert |
|---|---|
| `marche.py` | récupère les prix et les volumes d'un marché (Yahoo Finance, données publiques) |

Curieux ? Tu peux le lancer à la main, depuis le dossier de l'outil :

```
python outils/marche.py GC=F NQ=F
```

(`GC=F` = l'or, `NQ=F` = le Nasdaq. Sur Mac : `python3`.) Il affiche les données brutes. Il n'utilise que Python, rien d'autre à installer, et il ne passe aucun ordre.
