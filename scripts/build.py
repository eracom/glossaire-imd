#!/usr/bin/env python3
"""Construit le site Glossaire IMD.

Lit termes/*.md (une fiche par terme, sections ## EN / ## DE facultatives), sources.yml (ouvrages cités dans les fiches),
quiz/*.md (une question par titre « ## », réponses « - [x] » / « - [ ] », explication « > ») et consignes.yml (cartes consignes du mode Défi),
vérifie les données, puis écrit dans dist/ :
  - index.html          le site complet (données intégrées, fonctionne aussi en file://)
  - glossaire.json      toutes les fiches
  - quiz.json           tous les quiz rédigés
  - exports/<quiz>.gift.txt  chaque quiz rédigé au format GIFT (Moodle)

Usage : python3 scripts/build.py          construit
        python3 scripts/build.py --check  vérifie seulement (échoue en cas d'erreur)
"""
import json, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
STATUTS = {'brouillon', 'valide'}
RESERVED = {'quiz', 'composer', 'sources', 'defi'}   # ancres du site, interdites comme id de terme
LANGS = ['fr', 'en', 'de']          # le français est la langue de référence, obligatoire
errors, warnings = [], []
missing = {l: 0 for l in LANGS[1:]}

def split_langs(body, fname):
    """Le texte avant le premier « ## XX » est le français ; chaque « ## EN », « ## DE »… ouvre une langue."""
    parts = re.split(r'^##\s+([A-Za-z]{2})\s*$', body, flags=re.M)
    defs = {'fr': parts[0].strip()}
    for code, text in zip(parts[1::2], parts[2::2]):
        code = code.lower()
        if code not in LANGS or code == 'fr':
            errors.append(f'{fname} : section « ## {code.upper()} » inconnue (attendu : {", ".join(l.upper() for l in LANGS[1:])})'); continue
        if text.strip(): defs[code] = text.strip()
    return defs

def front_matter(path):
    txt = path.read_text(encoding='utf-8')
    m = re.match(r'^---\n(.*?)\n---\n(.*)$', txt, re.S)
    if not m:
        errors.append(f'{path.name} : en-tête --- manquant'); return {}, ''
    return yaml.safe_load(m.group(1)) or {}, m.group(2).strip()

SOURCE_KEYS = {'source', 'entree', 'citation-fr', 'citation-en', 'citation-de'}

def load_sources():
    src = yaml.safe_load((ROOT / 'sources.yml').read_text(encoding='utf-8')) or {}
    for k, s in src.items():
        if not isinstance(s, dict) or not s.get('sigle'): errors.append(f'sources.yml : « {k} » sans sigle')
    todo = sorted(k for k, s in src.items() if isinstance(s, dict) and not s.get('titre'))
    if todo: print(f'info : {len(todo)} source(s) sans titre, affichées « à identifier » : {", ".join(todo)}')
    return src

def term_sources(fm, fname, srcs):
    out = []
    for i, r in enumerate(fm.get('sources') or [], 1):
        if isinstance(r, str): r = {'source': r}
        if not isinstance(r, dict) or not r.get('source'):
            errors.append(f'{fname} : sources n° {i} sans champ « source »'); continue
        for k in set(r) - SOURCE_KEYS: errors.append(f'{fname} : sources n° {i}, champ « {k} » inconnu (attendu : {", ".join(sorted(SOURCE_KEYS))})')
        if r['source'] not in srcs: errors.append(f'{fname} : source « {r["source"]} » absente de sources.yml'); continue
        if any(o['source'] == r['source'] for o in out):
            warnings.append(f'{fname} : source « {r["source"]} » citée plusieurs fois (regrouper en une seule entrée)')
        cit = {l: str(r[f'citation-{l}']).strip() for l in LANGS if r.get(f'citation-{l}')}
        out.append(dict(source=r['source'], entree=r.get('entree'), citations=cit))
    return out

def load_terms(cats, srcs):
    terms = []
    for f in sorted((ROOT / 'termes').glob('*.md')):
        fm, body = front_matter(f)
        if not fm: continue
        defs = split_langs(body, f.name)
        statuts = {l: fm.get('statut' if l == 'fr' else f'statut-{l}', 'brouillon') for l in LANGS if defs.get(l)}
        t = dict(id=fm.get('id'), fr=fm.get('fr'), en=fm.get('en', ''), de=fm.get('de', ''),
                 categories=fm.get('categories') or [], voir=fm.get('voir-aussi') or [],
                 confondre=fm.get('ne-pas-confondre') or [], statut=statuts.get('fr', 'brouillon'),
                 note=fm.get('note'), sources=term_sources(fm, f.name, srcs), definition=defs.get('fr', ''), defs=defs, statuts=statuts)
        for l in LANGS[1:]:
            if not defs.get(l): missing[l] += 1
        if t['id'] in RESERVED: errors.append(f'{f.name} : id « {t["id"]} » réservé par le site ({", ".join(sorted(RESERVED))})')
        if t['id'] != f.stem: errors.append(f'{f.name} : id « {t["id"]} » différent du nom de fichier')
        for k in ('fr', 'definition'):
            if not t[k]: errors.append(f'{f.name} : champ « {k} » vide')
        for c in t['categories']:
            if c not in cats: errors.append(f'{f.name} : matière inconnue « {c} »')
        if not t['categories']: errors.append(f'{f.name} : aucune matière')
        for l, st in statuts.items():
            if st not in STATUTS: errors.append(f'{f.name} : statut{"" if l == "fr" else "-" + l} « {st} » (attendu : {", ".join(sorted(STATUTS))})')
        terms.append(t)
    ids = {t['id'] for t in terms}
    by = {t['id']: t for t in terms}
    for t in terms:
        for k, label in (('voir', 'voir-aussi'), ('confondre', 'ne-pas-confondre')):
            for x in t[k]:
                if x not in ids: warnings.append(f'{t["id"]}.md : {label} « {x} » ne correspond à aucune fiche (ignoré)')
            t[k] = [x for x in t[k] if x in ids and x != t['id']]
    for t in terms:  # « ne pas confondre » est toujours réciproque
        for x in t['confondre']:
            if t['id'] not in by[x]['confondre']: by[x]['confondre'].append(t['id'])
    for t in terms:
        t['voir'] = [x for x in t['voir'] if x not in t['confondre']]
    return terms

def load_quiz(path, ids, cats):
    fm, body = front_matter(path)
    if not fm: return None
    for k in ('id', 'titre', 'matiere'):
        if not fm.get(k): errors.append(f'quiz/{path.name} : champ « {k} » manquant')
    if fm.get('matiere') not in cats: errors.append(f'quiz/{path.name} : matière inconnue « {fm.get("matiere")} »')
    fm['termes'] = fm.get('termes') or []
    for x in fm['termes']:
        if x not in ids: warnings.append(f'quiz/{path.name} : terme « {x} » inconnu (ignoré)')
    fm['termes'] = [x for x in fm['termes'] if x in ids]
    qs, cur = [], None
    for n, line in enumerate(body.split('\n'), 1):
        s = line.strip()
        if s.startswith('## '):
            cur = dict(question=re.sub(r'^\d+\.\s*', '', s[3:]).strip(), opts=[], expl=[], multi=False)
            qs.append(cur)
        elif not s or re.fullmatch(r'-{3,}', s): continue
        elif cur is None: errors.append(f'quiz/{path.name} : texte avant la première question (« ## ») : « {s[:60]} »')
        elif m := re.match(r'^[-*] \[( |x|X)\]\s+(.+)$', s): cur['opts'].append((m.group(1) != ' ', m.group(2).strip()))
        elif s.startswith('>'): cur['expl'].append(s[1:].strip())
        elif re.fullmatch(r'\(plusieurs réponses\)', s, re.I): cur['multi'] = True
        else: errors.append(f'quiz/{path.name} : question {len(qs)}, ligne non reconnue : « {s[:60]} » (attendu : « - [x] », « - [ ] » ou « > explication »)')
    if body.strip() and not qs: errors.append(f'quiz/{path.name} : aucune question (chaque question commence par « ## »)')
    for i, c in enumerate(qs, 1):
        opts = c['opts']
        labels = [o.rstrip('.').lower() for _, o in opts]
        n_ok = sum(x for x, _ in opts)
        multi = n_ok > 1 or c['multi']  # cases à cocher même avec une seule bonne réponse
        typ = 'ouverte' if not opts else 'vrai-faux' if labels == ['vrai', 'faux'] else 'qcm-multiple' if multi else 'qcm'
        if opts and n_ok == 0: errors.append(f'quiz/{path.name} : question {i} sans bonne réponse cochée [x]')
        qs[i - 1] = dict(id=f"{fm['id']}-{i}", type=typ, question=c['question'],
                         options=[dict(texte=o, correct=x) for x, o in opts], explication=' '.join(x for x in c['expl'] if x))
    fm['questions'] = [q for q in qs if q['type'] != 'ouverte']  # le site ne gère pas encore les questions ouvertes
    return fm

CONSIGNE_KEYS = {'id', 'fr', 'en', 'de', 'strategie', 'concepts', 'matieres', 'statut'}

def load_consignes(cats):
    path = ROOT / 'consignes.yml'
    if not path.exists(): return {'source': None, 'strategies': {}, 'consignes': []}
    d = yaml.safe_load(path.read_text(encoding='utf-8')) or {}
    strat = d.get('strategies') or {}
    out, seen = [], set()
    for i, c in enumerate(d.get('consignes') or [], 1):
        where = f'consignes.yml : consigne n° {i}' + (f' « {c.get("id")} »' if isinstance(c, dict) and c.get('id') else '')
        if not isinstance(c, dict) or not c.get('id') or not c.get('fr'):
            errors.append(f'{where} sans « id » ou sans texte « fr »'); continue
        for k in set(c) - CONSIGNE_KEYS: errors.append(f'{where} : champ « {k} » inconnu (attendu : {", ".join(sorted(CONSIGNE_KEYS))})')
        if c['id'] in seen: errors.append(f'{where} : id en double')
        seen.add(c['id'])
        n = c.get('concepts', 1)
        if n not in (1, 2): errors.append(f'{where} : concepts doit valoir 1 ou 2')
        if c.get('strategie') not in strat: errors.append(f'{where} : stratégie « {c.get("strategie")} » absente de « strategies »')
        for m in c.get('matieres') or []:
            if m not in cats: errors.append(f'{where} : matière inconnue « {m} »')
        if c.get('statut', 'brouillon') not in STATUTS: errors.append(f'{where} : statut « {c.get("statut")} » (attendu : {", ".join(sorted(STATUTS))})')
        txt = {l: str(c[l]).strip() for l in LANGS if c.get(l)}
        for l, t in txt.items():
            if n == 2 and not ('{1}' in t and '{2}' in t): errors.append(f'{where} ({l}) : une consigne à deux concepts doit contenir {{1}} et {{2}}')
            if n == 1 and ('{1}' in t or '{2}' in t): errors.append(f'{where} ({l}) : {{1}}/{{2}} réservés aux consignes à deux concepts')
        out.append(dict(id=c['id'], textes=txt, strategie=c.get('strategie'), concepts=n, matieres=c.get('matieres') or [], statut=c.get('statut', 'brouillon')))
    for m in cats:
        if not any(not c['matieres'] or m in c['matieres'] for c in out if c['concepts'] == 1):
            warnings.append(f'consignes.yml : aucune consigne à un concept pour la matière « {m} »')
    return {'source': d.get('source'), 'strategies': strat, 'consignes': out}

def gift(quiz):
    e = lambda s: re.sub(r'([~=#{}:])', r'\\\1', s)
    out = [f"$CATEGORY: $course$/{quiz['matiere']}/{quiz['id']}", '']
    for q in quiz['questions']:
        head = f"::{q['id']}::[markdown]{e(q['question'])}"
        fb = f"####{e(q['explication'])}" if q['explication'] else ''
        if q['type'] == 'vrai-faux':
            out.append(f"{head} {{{'TRUE' if q['options'][0]['correct'] else 'FALSE'}{fb}}}")
        else:
            n = sum(o['correct'] for o in q['options'])
            w = lambda o: ('=' if o['correct'] else '~') if q['type'] == 'qcm' else (f"~%{100 // n}%" if o['correct'] else '~%-100%')
            out.append(head + ' {\n' + '\n'.join(f"  {w(o)}{e(o['texte'])}" for o in q['options']) + f"\n  {fb}\n}}")
        out.append('')
    return '\n'.join(out)

def embed(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

def main():
    cats = yaml.safe_load((ROOT / 'categories.yml').read_text(encoding='utf-8'))
    srcs = load_sources()
    terms = load_terms(cats, srcs)
    ids = {t['id'] for t in terms}
    quizzes = [q for q in (load_quiz(f, ids, cats) for f in sorted((ROOT / 'quiz').glob('*.md'))) if q]
    defi = load_consignes(cats)
    for w in warnings: print('attention :', w)
    for l, n in missing.items():
        if n: print(f'info : {n} fiche(s) sans définition {l.upper()} (le site affiche le français)')
    for e in errors: print('ERREUR :', e)
    if errors: sys.exit(1)
    print(f'{len(terms)} termes ({sum(1 for t in terms if t["sources"])} avec sources), {len(quizzes)} quiz, {sum(len(q["questions"]) for q in quizzes)} questions rédigées, {len(defi["consignes"])} consignes de défi')
    if '--check' in sys.argv: return
    terms.sort(key=lambda t: t['fr'].lower())
    data = {'categories': cats, 'sources': srcs, 'termes': terms}
    DIST.mkdir(exist_ok=True); (DIST / 'exports').mkdir(exist_ok=True)
    page = (ROOT / 'src' / 'template.html').read_text(encoding='utf-8')
    page = page.replace('__DATA__', embed(data)).replace('__QUIZ__', embed(quizzes)).replace('__DEFI__', embed(defi))
    (DIST / 'index.html').write_text(page, encoding='utf-8')
    (DIST / 'glossaire.json').write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    (DIST / 'quiz.json').write_text(json.dumps(quizzes, ensure_ascii=False, indent=1), encoding='utf-8')
    for q in quizzes:
        (DIST / 'exports' / f"{q['id']}.gift.txt").write_text(gift(q), encoding='utf-8')
    print('→ dist/index.html')

if __name__ == '__main__':
    main()
