# Claude + TradingView

**Tu tapes « analyse l'or », « analyse le Nasdaq », « analyse Tesla »... N'importe quel marché de TradingView : actions, indices, crypto, forex, matières premières. Claude lit le graphique, propose une entrée, un stop et un objectif, puis un sceptique attaque le plan avant que tu cliques.**
Outil gratuit de [@tradingtchaba](https://www.instagram.com/tradingtchaba/).

## Démarrer en 3 clics

1. **Télécharge l'outil** : bouton vert **Code** en haut de cette page, puis **Download ZIP**. Dézippe le dossier.
2. **Ouvre le dossier avec [Claude Code](https://claude.com/claude-code)** : dans un terminal, va dans le dossier et tape `claude`.
3. **Tape : `démarre`**. Claude installe tout seul le connecteur officiel TradingView. Toi, tu tapes juste `/mcp` et tu te connectes à ton compte TradingView.

Ensuite, **n'importe quel marché** : `analyse l'or`, `analyse le nasdaq`, `analyse le cac`, `analyse le bitcoin`, `analyse apple`, `analyse tesla`, `analyse eurusd`... ou `/analyse <symbole>`.

## Ce que tu reçois à chaque analyse

| | |
|---|---|
| 📈 La lecture | tendance, niveaux clés, indicateurs, actu et annonces à venir |
| 🎯 Le plan | entrée, stop, objectif, gain / risque, taille selon ton risque |
| 🛑 Le sceptique | toutes les raisons de NE PAS prendre le trade |
| ✅ Le verdict | ACHETER, VENDRE, ATTENDRE ou PASSER |

Chaque analyse est enregistrée dans `analyses/`.

## À savoir

- Le **connecteur officiel TradingView** demande un **abonnement TradingView payant** (Essential ou plus). Il a une limite d'appels par jour : 10 en Essential, 20 en Plus, 50 en Premium, 500 en Ultimate. Une analyse en utilise 4 au maximum (2 en mode « éco » : `analyse l'or éco`).
- **Pas d'abonnement payant ?** L'outil marche quand même en **mode gratuit**, avec les données publiques de Yahoo Finance. Il te faut seulement Python 3 (déjà sur Mac ; sur Windows : [python.org](https://www.python.org/downloads/)).
- L'outil **ne passe aucun ordre**, ne se connecte à aucun courtier et ne touche à rien sur ton compte TradingView (lecture seulement).
- **Ce n'est pas un conseil en investissement.** Le trading peut faire perdre de l'argent. C'est toi qui décides, toujours.

## Ce qu'il y a dedans

```
CLAUDE.md                   les règles que Claude suit, et l'installation du connecteur
.claude/commands/analyse.md le déroulé d'une analyse et la règle du verdict
.claude/agents/             le stratège et le sceptique
outils/marche.py            le mode gratuit (Python seul, rien à installer)
config.exemple.json         tes marchés et ton risque
```

Licence MIT.
