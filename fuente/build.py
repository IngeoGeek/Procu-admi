# -*- coding: utf-8 -*-
"""Construye dist/: index.html autocontenido + sw.js + manifest + íconos (app de estudio PGN 243-2026)."""
import json, base64, os, re, sys, shutil, hashlib, math
from collections import Counter
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, 'content'))
import base, m_f1, m_f2a, m_f2b, m_f3, m_f4, ensayos

packs = m_f1.MODS + m_f2a.MODS + m_f2b.MODS + m_f3.MODS + m_f4.MODS
mods = sorted([p['mod'] for p in packs], key=lambda m: int(m['n']))
qs = [q for p in packs for q in p['qs']]
# banco ampliado (v1.3): content/banco/x_Mnn.py con QS (MQ) y EX; ids nuevos, los anteriores no cambian
import glob, importlib
BANCO_EX = {}
for f in sorted(glob.glob(os.path.join(ROOT, 'content', 'banco', 'x_M*.py'))):
    mod_ = importlib.import_module('banco.' + os.path.basename(f)[:-3])
    for q in mod_.QS:
        q['m'] = q['id'][:3]
        qs.append(q)
    BANCO_EX.update(mod_.EX)
cards = [c for p in packs for c in p['cards']]
LIBIDS = {l['id'] for l in base.LIB}
from balance import B
import ex_f1, ex_f2a, ex_f2b, ex_f3, ex_f4
EX = {**ex_f1.EX, **ex_f2a.EX, **ex_f2b.EX, **ex_f3.EX, **ex_f4.EX, **BANCO_EX}
for q in qs: q['ex'] = EX.get(q['id'], '').strip()
assert not set(EX) - {q['id'] for q in qs}, set(EX) - {q['id'] for q in qs}
for q in qs:
    for i, t in B.get(q['id'], {}).items(): q['o'][i]['t'] = t
assert not set(B) - {q['id'] for q in qs}, set(B) - {q['id'] for q in qs}

# audioclase de repaso por módulo (voz del teléfono): «Para recordarlo» y trampas de cada lección
for m in mods:
    parts = [f"Repaso rápido del módulo {m['n']}: {m['t']}."]
    for l in m['micro']:
        parts.append(l['t'] + '.')
        if l['rec']: parts.append('Para recordarlo: ' + l['rec'])
        if l['trampa']: parts.append('Trampa típica: ' + l['trampa'])
    m['audio'] = {'t': f"Repaso rápido · {m['t']}", 'txt': '\n'.join(parts)}

# ---- validación ----
err = []
ids = Counter(q['id'] for q in qs)
err += [f'id duplicado {k}' for k, v in ids.items() if v > 1]
cids = Counter(c['id'] for c in cards)
err += [f'ficha duplicada {k}' for k, v in cids.items() if v > 1]
MIDS = {m['id'] for m in mods}
for q in qs:
    if len(q['o']) != 4: err.append('opciones != 4 en ' + q['id'])
    if sum(o['ok'] for o in q['o']) != 1: err.append('correctas != 1 en ' + q['id'])
    if any(not o['fb'] for o in q['o']): err.append('opción sin explicación en ' + q['id'])
    if len(q.get('ex', '')) < 400: err.append('explicación ampliada corta o ausente en ' + q['id'])
    if q['m'] not in MIDS: err.append('módulo inexistente ' + q['id'])
    if q.get('lib') and q['lib'] not in LIBIDS: err.append('lib inexistente ' + q['id'] + ' ' + q['lib'])
    if q['p'].endswith('…') or q['p'].endswith('...'): err.append('enunciado con puntos suspensivos ' + q['id'])
    for o in q['o']:
        if o['t'][:1].isupper() and not re.match(r'^(CCO|CC|BUSCARV|DIA|SUMA|CONTAR|CONCATENAR|PROMEDIO|MIPG|SIRI|=|División|Oficina|Procuraduría|Secretaría|Sala|Fiscalía|Contraloría|Registraduría|Defensoría|Excel|Word|Outlook|Ctrl|F4|SI\(|BUSCARX|Ley|Decreto|Inicio|Insertar|Archivo|Datos|Vista|Revisar|Referencias|Formato|Para|Windows|Alt|Ctrl)', o['t']): err.append(f"opción con mayúscula inicial {q['id']}: {o['t'][:30]}")
for m in mods:
    for l in m['micro']:
        for f in l['fuentes']:
            if f not in LIBIDS: err.append('fuente inexistente ' + l['id'] + ' ' + f)
for mid in base.ORDEN:
    if mid not in MIDS: err.append('orden con módulo inexistente ' + mid)
for e in ensayos.ENSAYOS:
    for mid in e['mods']:
        if mid not in MIDS: err.append('ensayo con módulo inexistente ' + e['id'])
if err:
    print('\n'.join(err)); sys.exit(1)

longest = [q['id'] for q in qs if len(q['o'][0]['t']) == max(len(o['t']) for o in q['o'])]
shortest = [q['id'] for q in qs if len(q['o'][0]['t']) == min(len(o['t']) for o in q['o'])]
print(f'módulos {len(mods)} · lecciones {sum(len(m["micro"]) for m in mods)} · casos {len(qs)} · fichas {len(cards)} · normas {len(base.LIB)} · lecturas {len(ensayos.ENSAYOS)}')
print(f'correcta más larga en {len(longest)}/{len(qs)} ({100*len(longest)//len(qs)} %) · más corta en {len(shortest)}')
print('por módulo:', dict(Counter(q['m'] for q in qs)))
print('explicación ampliada: promedio', sum(len(q['ex'].split()) for q in qs)//len(qs), 'palabras · mínima', min(len(q['ex'].split()) for q in qs))
print('comportamentales:', sum(q['k'] == 'comp' for q in qs), '· sin norma verificada (v=False):', sum(not q['v'] for q in qs))
if '--largas' in sys.argv: print('largas:', longest)

PLAN = open(os.path.join(ROOT, 'content', 'plan.md'), encoding='utf-8').read()
PLAN_APP = re.sub(r'^# ', '## ', PLAN, count=1)
from dif3 import SUBE as _SUBE3
_ids3 = {q['id'] for q in qs}
assert not set(_SUBE3) - _ids3, set(_SUBE3) - _ids3
for q in qs:
    if q['id'] in _SUBE3: q['d'] = 3
DATA = {'pyr': [], 'ejes': [], 'notas': [], 'gnotas': [], 'ensayos': ensayos.ENSAYOS, 'grupos': ensayos.GRUPOS, 'podcasts': [],
        'meta': base.META, 'lib': base.LIB, 'mods': mods, 'qs': qs, 'cards': cards, 'terminos': base.TERMINOS,
        'orden': {'ambas': base.ORDEN}, 'plan': PLAN_APP}
data_js = json.dumps(DATA, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
data_js = re.sub(r'(\d) (%|SMMLV|horas)', '\\1\u00a0\\2', data_js)

# ---- ensamblar ----
src = os.path.join(ROOT, 'src'); dist = os.path.join(ROOT, 'dist')
shutil.rmtree(dist, ignore_errors=True); os.makedirs(os.path.join(dist, 'icons')); os.makedirs(os.path.join(dist, 'descargas'))
fs = os.path.join(ROOT, 'node_modules/@fontsource')
def b64(p): return 'data:font/woff2;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
css = open(os.path.join(src, 'styles.css'), encoding='utf-8').read()
css = css.replace('__FONT_BALOO__', b64(f'{fs}/baloo-2/files/baloo-2-latin-800-normal.woff2'))
for w in ('400', '700', '800'): css = css.replace(f'__FONT_N{w}__', b64(f'{fs}/nunito/files/nunito-latin-{w}-normal.woff2'))
js = open(os.path.join(src, 'app.js'), encoding='utf-8').read()
html = open(os.path.join(src, 'index.html'), encoding='utf-8').read()
html = html.replace('__CSS__', css).replace('/*@@DATA@@*/null', data_js).replace('__JS__', js)
open(os.path.join(dist, 'index.html'), 'w', encoding='utf-8').write(html)
shutil.copy(os.path.join(dist, 'index.html'), os.path.join(dist, 'descargas', 'estudio-pgn-243-un-solo-archivo.html'))
ver = hashlib.sha1(html.encode()).hexdigest()[:10]
open(os.path.join(dist, 'sw.js'), 'w').write(open(os.path.join(src, 'sw.js')).read().replace('__VERSION__', ver))
manifest = {'name': 'Estudio PGN · Auxiliar Administrativo 5AM-09', 'short_name': 'Estudio PGN', 'description': 'Preparación del concurso de la Procuraduría General de la Nación, convocatoria 243-2026, sin internet.',
            'start_url': './index.html#inicio', 'scope': './', 'display': 'standalone', 'orientation': 'portrait', 'background_color': '#EEF3F8', 'theme_color': '#063853', 'lang': 'es-CO',
            'icons': [{'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                      {'src': 'icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]}
json.dump(manifest, open(os.path.join(dist, 'manifest.webmanifest'), 'w'), ensure_ascii=False, indent=1)

# íconos: carpeta de archivo con visto bueno, en los colores de la entidad
from PIL import Image, ImageDraw
def icon(size, mask=False):
    S = 4 * size; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if mask: d.rectangle([0, 0, S, S], fill='#063853')
    else: d.rounded_rectangle([0, 0, S - 1, S - 1], radius=S // 5, fill='#063853')
    sc = 0.56 if mask else 0.66; w = S * sc; h = w * 0.78; x0 = (S - w) / 2; y0 = (S - h) / 2 + S * 0.02; ink = S // 36
    d.rounded_rectangle([x0, y0, x0 + w * 0.42, y0 + h * 0.22], radius=S // 60, fill='#FFE601')
    d.rounded_rectangle([x0, y0 + h * 0.12, x0 + w, y0 + h], radius=S // 40, fill='#FFE601')
    cx, cy, r = x0 + w * 0.5, y0 + h * 0.58, h * 0.26
    d.line([(cx - r * 0.9, cy), (cx - r * 0.2, cy + r * 0.7), (cx + r * 1.0, cy - r * 0.6)], fill='#063853', width=ink * 3, joint='curve')
    return im.resize((size, size), Image.LANCZOS)
icon(192).save(os.path.join(dist, 'icons/icon-192.png')); icon(512).save(os.path.join(dist, 'icons/icon-512.png')); icon(512, True).save(os.path.join(dist, 'icons/maskable-512.png'))
open(os.path.join(dist, '.nojekyll'), 'w').write('')
print('dist listo:', round(os.path.getsize(os.path.join(dist, 'index.html')) / 1024), 'KB · versión', ver)
