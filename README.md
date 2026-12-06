# Claude + TradingView

**Tu tapes « analyse l'or », « analyse le Nasdaq », « analyse Tesla »... N'importe quel marché de TradingView : actions, indices, crypto, forex, matières premières.** Claude lit le graphique, propose une entrée, un stop et un objectif, puis un sceptique attaque le plan avant que tu cliques.
Outil gratuit de [@tradingtchaba](https://www.instagram.com/tradingtchaba/).

## 1. Avant de commencer (une seule fois)

**Claude Code**, l'outil d'Anthropic qui fait tourner tout ça. Il demande un abonnement Claude payant (Pro ou plus).

- **Windows** : ouvre PowerShell (menu Démarrer, tape « PowerShell ») et colle cette ligne :
  ```
  irm https://claude.ai/install.ps1 | iex
  ```
- **Mac** : ouvre Terminal et colle cette ligne :
  ```
  curl -fsSL https://claude.ai/install.sh | bash
  ```

**Un compte TradingView payant** (Essential ou plus), pour le connecteur officiel TradingView.

**Pas d'abonnement TradingView payant ?** L'outil marche quand même, en mode gratuit (données publiques Yahoo Finance). Il te faut alors **Python 3** : installe-le depuis [python.org/downloads](https://www.python.org/downloads/). Sur Windows, coche **« Add python.exe to PATH »** au début de l'installation.

## 2. Démarrer

1. **Télécharge l'outil** : bouton vert **Code** en haut de cette page, puis **Download ZIP**. Dézippe le dossier où tu veux.
2. **Lance-le** :
   - **Windows** : double-clique sur **DEMARRER** (le fichier `DEMARRER.bat`), dans le dossier.
   - **Mac** : ouvre Terminal, tape `cd ` (avec l'espace), glisse le dossier dans la fenêtre, Entrée. Puis tape `claude "démarre"` et Entrée.
3. **La première fois**, Claude demande si tu fais confiance à ce dossier : réponds oui.
4. **Branche TradingView** : Claude installe le connecteur officiel tout seul. Toi, tu tapes `/mcp`, tu choisis `mcp-tradingview`, et tu te connectes à ton compte TradingView dans le navigateur. Claude ne voit jamais ton mot de passe. Pas d'abonnement payant ? Saute cette étape.

Ensuite, tape **`analyse l'or`**.

## 3. Ce que tu peux taper

| Tu tapes | Tu obtiens |
|---|---|
| `analyse l'or`, `analyse le nasdaq`, `analyse le cac`, `analyse le bitcoin`, `analyse apple`, `analyse tesla`, `analyse eurusd`... | l'analyse complète du marché que tu veux |
| `analyse l'or éco` | la même analyse avec 2 appels au connecteur au lieu de 4 |
| `/analyse OANDA:XAUUSD` | l'analyse d'un symbole TradingView précis |
| `mon risque : 1 %` | Claude enregistre ton risque par trade |

## Ce que tu reçois à chaque analyse

| | |
|---|---|
| 📈 La lecture | tendance, niveaux clés, indicateurs, actu et annonces à venir |
| 🎯 Le plan | entrée, stop, objectif, gain / risque, taille selon ton risque |
| 🛑 Le sceptique | toutes les raisons de NE PAS prendre le trade |
| ✅ Le verdict | ACHETER, VENDRE, ATTENDRE ou PASSER |

Chaque analyse est enregistrée dans `analyses/`.

## Un souci ?

- **« claude n'est pas reconnu »** : Claude Code n'est pas installé, ou la fenêtre était déjà ouverte pendant l'installation. Refais la partie 1, ferme tout, relance.
- **« Python est introuvable »** : installe Python (partie 1) en cochant « Add python.exe to PATH », puis relance.
- **Windows affiche un avertissement sur `DEMARRER.bat`** : c'est un simple fichier texte, tu peux l'ouvrir avec le Bloc-notes pour le lire. Tu peux aussi t'en passer : dans le dossier, clique dans la barre d'adresse, tape `cmd`, Entrée, puis tape `claude`.
- **Claude demande une autorisation** : il veut lancer `outils/marche.py` ou enregistrer un fichier dans ce dossier. Réponds oui.
- **Pas de données pour un marché** : il est peut-être fermé, ou le nom n'est pas reconnu. Essaie un autre nom, ou son symbole.
- **`mcp-tradingview` n'apparaît pas quand tu tapes `/mcp`** : ferme Claude Code, relance l'outil (partie 2), puis retape `/mcp`.
- **« Limite atteinte » côté TradingView** : le connecteur a un nombre d'appels par jour (voir « À savoir »). Passe en mode éco, ou attends demain.
- **Autre chose** : écris ton problème à Claude, tel quel. Il connaît ce dossier.

## À savoir

- Le connecteur officiel TradingView a une limite d'appels par jour : 10 en Essential, 20 en Plus, 50 en Premium, 500 en Ultimate. Une analyse en utilise 4 au maximum, 2 en mode éco.
- L'outil ne touche à rien sur ton compte TradingView : lecture seulement.
- L'outil **ne passe aucun ordre** et ne se connecte à aucun courtier.
- **Ce n'est pas un conseil en investissement.** Le trading peut faire perdre de l'argent. C'est toi qui décides, toujours.

## Ce qu'il y a dedans

| Fichier ou dossier | À quoi il sert | Tu y touches ? |
|---|---|---|
| `DEMARRER.bat` | lance l'outil sur Windows, en double-cliquant | oui, pour démarrer |
| `README.md` | cette page | à lire |
| `CLAUDE.md` | les règles que Claude suit, et l'installation du connecteur | non |
| `.claude/` | le stratège, le sceptique, la commande `/analyse` et les autorisations ([détail](.claude/README.md)) | non |
| `outils/` | le mode gratuit ([détail](outils/README.md)) | non |
| `analyses/` | chaque analyse y est enregistrée ([détail](analyses/README.md)) | à lire |
| `config.exemple.json` | modèle de réglages. Claude crée ton `config.json` quand tu lui donnes ton risque | non |
| `LICENSE` | licence MIT : tu peux modifier et partager | non |

Licence MIT.
