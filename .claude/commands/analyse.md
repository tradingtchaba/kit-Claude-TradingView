---
description: Analyse un marché avec TradingView (ou en mode gratuit), puis le sceptique attaque le plan. Exemple : /analyse or
argument-hint: or | nasdaq | cac | bitcoin | apple | tesla | eurusd | n'importe quel marché
---

Analyse le marché : **$ARGUMENTS** (si vide, prends le premier marché de `config.json`, sinon l'or).

## 1. Le symbole
| Le marché dit | TradingView | Mode gratuit (Yahoo) |
|---|---|---|
| or, gold, xau | `OANDA:XAUUSD` | `GC=F` |
| nasdaq, us100 | `NASDAQ:NDX` | `NQ=F` |
| cac, cac 40 | `EURONEXT:PX1` | `^FCHI` |
| eurusd, euro dollar | `FX:EURUSD` | `EURUSD=X` |
| bitcoin, btc | `BITSTAMP:BTCUSD` | `BTC-USD` |
N'importe quel autre marché (actions, indices, crypto, matières premières, forex) : `search_symbols` (1 appel) pour trouver le symbole TradingView. En mode gratuit, utilise le symbole Yahoo Finance (ex. Apple `AAPL`, Tesla `TSLA`, LVMH `MC.PA`, Nvidia `NVDA`, ethereum `ETH-USD`, pétrole `CL=F`, argent `SI=F`, DAX `^GDAXI`).

## 2. Les données (4 appels maximum)
**Si le connecteur `mcp-tradingview` répond** :
1. `get_ohlcv` : bougies 1 heure, les 120 dernières.
2. `get_technicals_rating` : sur 1 heure (RSI, MACD, moyennes mobiles, note globale).
3. `get_news` : les derniers titres du symbole.
4. `get_economic_calendar` : les annonces importantes des prochaines 24 heures pour la devise concernée (USD pour l'or et le Nasdaq, EUR pour le CAC 40).
Si l'utilisateur a dit « éco », fais seulement 1 et 3. Dis combien d'appels tu as utilisés.

**Sinon (pas d'abonnement, connecteur absent ou limite du jour atteinte)** : dis-le en une ligne, puis lance `python outils/marche.py <symbole Yahoo>` (sur Mac `python3`) et cherche les actualités du jour avec WebSearch. C'est le « mode gratuit ».

## 3. La lecture
En 5 lignes : tendance (1 h et la journée), niveaux clés (plus haut et plus bas du jour et de la veille), ce que disent les indicateurs, l'actu et les annonces qui arrivent.

## 4. Le plan : agent `stratege`
Donne-lui toutes les données et `config.json`. Il propose entrée, stop, objectif, ou « pas de trade ».

## 5. L'attaque : agent `sceptique`
Donne-lui TOUT, plan compris. Il doit attaquer.

## 6. Le verdict
- ACHETER (ou VENDRE) seulement si le stratège a un plan avec un rapport gain / risque d'au moins 1,5 ET que le sceptique n'a aucune objection BLOQUANTE.
- Sinon ATTENDRE si le plan est bon mais le moment mauvais, sinon PASSER.

Affiche, puis enregistre dans `analyses/AAAA-MM-JJ_HHMM_<marché>.md` :

```
# <Marché> · <date heure> · <TradingView | mode gratuit>
## Verdict : <ACHETER | VENDRE | ATTENDRE | PASSER>
**La lecture** ...
**Le plan** Entrée ... · Stop ... · Objectif ... · Gain / risque ... · Risque ... % du compte
**Le sceptique** BLOQUANT : ... / À SURVEILLER : ...
**Ce qui ferait changer d'avis** ...
Appels TradingView utilisés : N
Analyse automatique, pas un conseil. C'est toi qui décides.
```
