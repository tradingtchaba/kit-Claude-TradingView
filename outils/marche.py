# -*- coding: utf-8 -*-
"""Salle de marché Claude : récupère les données publiques du marché (sans clé, sans compte).

Usage : python outils/marche.py            -> lit config.json (ou config.exemple.json)
        python outils/marche.py GC=F NQ=F  -> symboles Yahoo Finance au choix

Sortie : un JSON sur la sortie standard, lu par les agents de la salle.
Ce script LIT seulement des prix publics. Il ne passe aucun ordre et ne touche à aucun compte.
"""
import json, os, sys, time, urllib.request, statistics

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOMS = {'GC=F': 'Or (contrat à terme)', 'NQ=F': 'Nasdaq 100 (contrat à terme)', '^FCHI': 'CAC 40',
        'EURUSD=X': 'Euro / dollar', 'BTC-USD': 'Bitcoin', 'SI=F': 'Argent', 'CL=F': 'Pétrole WTI'}


def config():
    for nom in ('config.json', 'config.exemple.json'):
        p = os.path.join(ICI, nom)
        if os.path.exists(p):
            with open(p, encoding='utf-8') as f:
                return json.load(f)
    return {'marches': ['GC=F', 'NQ=F']}


def bougies(sym, intervalle='15m', duree='5d'):
    url = f'https://query1.finance.yahoo.com/v8/finance/chart/{urllib.request.quote(sym)}?interval={intervalle}&range={duree}'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (salle-de-marche-claude)'})
    with urllib.request.urlopen(req, timeout=20) as r:
        d = json.loads(r.read())['chart']['result'][0]
    q = d['indicators']['quote'][0]
    B = [dict(t=t, o=o, h=h, l=l, c=c, v=v or 0) for t, o, h, l, c, v in
         zip(d['timestamp'], q['open'], q['high'], q['low'], q['close'], q['volume']) if None not in (o, h, l, c)]
    return B, d.get('meta', {})


def analyse(sym):
    B, meta = bougies(sym)
    if len(B) < 30:
        return dict(symbole=sym, erreur='pas assez de données')
    der = B[-1]
    ferme = time.time() - der['t'] > 3 * 3600  # aucune bougie depuis 3 h : marché fermé (week-end, nuit)
    vols = [b for b in B if b['v']]
    vd = vols[-1] if vols else der  # dernière bougie qui a vraiment un volume
    # volume anormal : la dernière bougie comparée aux bougies de la MÊME heure les jours d'avant
    heure = time.gmtime(vd['t'])[3:5]
    memes = [b['v'] for b in B[:-1] if b['t'] < vd['t'] and time.gmtime(b['t'])[3:5] == heure and b['v']]
    moy = statistics.mean(memes) if memes else 0
    ratio = round(vd['v'] / moy, 2) if moy else None
    # amplitude moyenne (ATR simplifié sur 14 bougies)
    tr = [max(b['h'] - b['l'], abs(b['h'] - a['c']), abs(b['l'] - a['c'])) for a, b in zip(B[-15:-1], B[-14:])]
    atr = round(statistics.mean(tr), 4)
    # niveaux de la veille (jour UTC précédent)
    jours = sorted({time.strftime('%Y-%m-%d', time.gmtime(b['t'])) for b in B})
    jour = lambda b: time.strftime('%Y-%m-%d', time.gmtime(b['t']))
    veille = [b for b in B if len(jours) > 1 and jour(b) == jours[-2]]
    auj = [b for b in B if jour(b) == jours[-1]]
    return dict(
        symbole=sym, nom=NOMS.get(sym, meta.get('shortName', sym)), devise=meta.get('currency'),
        heure_utc=time.strftime('%Y-%m-%d %H:%M', time.gmtime(der['t'])), marche_ferme=ferme,
        dernier_prix=round(der['c'], 4), variation_1h_pct=round((der['c'] / B[-5]['c'] - 1) * 100, 3),
        volume_derniere_bougie=vd['v'], heure_volume_utc=time.strftime('%H:%M', time.gmtime(vd['t'])), volume_moyen_meme_heure=round(moy), ratio_volume=ratio,
        volume_anormal=bool(ratio and ratio >= 2), atr_15m=atr,
        jour_en_cours=jours[-1], haut_jour_en_cours=round(max(b['h'] for b in auj), 4), bas_jour_en_cours=round(min(b['l'] for b in auj), 4),
        jour_precedent=jours[-2] if len(jours) > 1 else None,
        haut_veille=round(max(b['h'] for b in veille), 4) if veille else None,
        bas_veille=round(min(b['l'] for b in veille), 4) if veille else None,
        dernieres_bougies=[dict(heure=time.strftime('%H:%M', time.gmtime(b['t'])), ouverture=round(b['o'], 4), haut=round(b['h'], 4),
                                bas=round(b['l'], 4), cloture=round(b['c'], 4), volume=b['v']) for b in B[-8:]])


def main():
    syms = sys.argv[1:] or config().get('marches', ['GC=F', 'NQ=F'])
    out = dict(genere_utc=time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime()), source='Yahoo Finance (données publiques, parfois en retard)',
               avertissement='Données d information seulement. Aucun ordre n est passé.', marches=[])
    for s in syms:
        try:
            out['marches'].append(analyse(s))
        except Exception as e:
            out['marches'].append(dict(symbole=s, erreur=str(e)[:200]))
    sys.stdout.reconfigure(encoding='utf-8')
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
