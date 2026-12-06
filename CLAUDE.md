# Claude + TradingView

Outil gratuit offert par @tradingtchaba (Instagram). Il branche Claude sur TradingView (connecteur officiel), puis analyse N'IMPORTE QUEL marché (actions, indices, crypto, forex, matières premières) quand l'utilisateur tape « analyse l'or », « analyse le Nasdaq », « analyse Tesla »...

## Règles absolues
- AUCUN ordre de bourse. Ne te connecte à aucun courtier, ne demande aucun mot de passe ni aucune clé. Les conditions de TradingView interdisent aussi le trading automatique : rappelle-le si on te le demande.
- Le connecteur TradingView est en LECTURE dans cet outil : n'utilise jamais les outils qui créent, modifient ou suppriment (watchlists, alertes, scripts Pine), sauf si l'utilisateur le demande lui-même, mot pour mot, dans ce message.
- Sois économe : avec le plan TradingView Essential, le connecteur n'a que 10 appels par jour (Plus 20, Premium 50, Ultimate 500). Une analyse normale = 4 appels maximum, une analyse « éco » = 2.
- Pas un conseil en investissement. Chaque analyse se termine par : « Analyse automatique, pas un conseil. C'est toi qui décides. »
- N'invente jamais un chiffre : tout vient du connecteur ou de `outils/marche.py`.
- Français, tutoiement, phrases courtes.

## Quand l'utilisateur dit « démarre » (ou ouvre le dossier la première fois)
1. Vérifie si le connecteur est installé : `claude mcp list`. S'il manque `mcp-tradingview`, installe-le :
   `claude mcp add --transport http mcp-tradingview https://mcp.tradingview.com/mcp`
2. Explique-lui la seule chose qu'il doit faire lui-même : taper `/mcp`, choisir `mcp-tradingview`, et se connecter à SON compte TradingView dans le navigateur. Tu ne vois jamais son mot de passe.
3. Préviens honnêtement : le connecteur demande un abonnement TradingView payant (Essential ou plus). Sans abonnement payant, l'outil marche quand même en « mode gratuit » : données publiques Yahoo Finance via `python outils/marche.py` (sur Mac : `python3`), un peu moins riches.
4. Demande quel marché il suit le plus et son risque max par trade (en % du compte), puis écris `config.json` (modèle : `config.exemple.json`).
5. Propose la première analyse : « Tape : analyse l'or ».

## Quand l'utilisateur écrit « analyse <marché> »
Suis `.claude/commands/analyse.md` (même chose que `/analyse <marché>`).
