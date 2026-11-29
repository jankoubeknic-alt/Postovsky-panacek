# Vyrobí obrazky_vstup/<obec>/prompty.md, kopie.csv a mapa.csv z dat v kapitolách (podzim.py, zima.py ...).
#   python3 nastroje/prompty/gen2.py . podzim zima jaro leto2
# Obce z modulů přepíše celé, proto ruční úpravy prompty.md dělej tady v modulech, ne v souborech obcí.
# Krakonošov, Myší Lhota, Lhotka a další obce z prvního generátoru tu nejsou, jejich prompty.md se upravují ručně.
import csv, importlib, os, re, shutil, sys

KOREN = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

STYL = ("Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, "
        "soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, "
        "gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. "
        "No text, no letters, no numbers, no signature, no frame.")
STYL_VEC = ("Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, "
            "soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, "
            "gentle humour. Not photorealistic, not 3D. No text, no letters, no numbers, no signature, no frame.")
KRUH = "the whole {co} inside the central circle of the picture (it will be cut into a circle). Plain flat off-white background (#F2F3EC), no scenery."


def prompt(druh, popis):
    popis = ' '.join(popis.split())
    if druh == 'S':
        return ("Create an image in portrait orientation, aspect ratio 2:3.\n" + STYL + "\n" + popis +
                "\nNo people and no animals anywhere. Keep the top and bottom edges calm, they will be cropped.")
    if druh == 'P':
        return ("Create a square image (1:1).\n" + STYL + "\nHead-and-shoulders portrait facing the viewer, centred, " +
                KRUH.format(co='head') + "\nCharacter: " + popis)
    if druh == 'F':
        return ("Create a square image (1:1).\n" + STYL + "\nCentred composition, " + KRUH.format(co='figure or group') +
                "\nCharacter: " + popis)
    if druh == 'M':
        return ("Create a square image (1:1).\n" + STYL + "\nOne object or place, centred, " + KRUH.format(co='object') +
                "\nObject: " + popis)
    if druh in 'EO':
        return ("Edit the attached picture. Keep everything exactly the same: the composition, the style, the colours, the light "
                "and the position and size of every object. Change only this: " + popis +
                "\nKeep the same portrait size and aspect ratio. No people and no animals. No text, no letters, no numbers, no signature, no frame.")
    if druh == 'V':
        return ("Create a square image (1:1).\n" + STYL_VEC + "\nOne single object, centred, seen slightly from above, filling about 70 % "
                "of the picture, plain flat off-white background (#F2F3EC), a small soft shadow under it, nothing else.\nObject: " + popis)
    raise ValueError(druh)


def tabulka(cesta):
    if not os.path.exists(cesta):
        return []
    with open(cesta, encoding='utf-8') as f:
        radky = [r for r in f if r.strip() and not r.lstrip().startswith('#')]
    return list(csv.DictReader(radky, delimiter=';'))


def zpracuj(o):
    oid = o['id']
    data = os.path.join(KOREN, 'data', oid)
    cile = {r['id']: r for r in tabulka(os.path.join(data, 'cile.csv'))}
    karty = {r['id']: r for r in tabulka(os.path.join(data, 'karty.csv'))}
    etapa = {r['klic']: r['hodnota'] for r in tabulka(os.path.join(data, 'etapa.csv'))}
    etapy = {r['id']: r for r in tabulka(os.path.join(KOREN, 'data', 'etapy.csv'))}
    zmeny = {}
    for tab in ('kombinace.csv', 'kazdy_tah.csv'):
        for r in tabulka(os.path.join(data, tab)):
            for m in re.finditer(r'ikona:([a-z0-9_]+):([^\s;]+)', r.get('efekt') or ''):
                zmeny.setdefault(m.group(1), set()).add(m.group(2))
    vrstvy = {os.path.splitext(os.path.basename(r['obrazek']))[0] for r in tabulka(os.path.join(data, 'vrstvy.csv')) if r.get('obrazek')}
    bez_vs = lambda t: t.replace('\ufe0f', '')
    problemy = []

    gen = o['gen']
    kopie = o.get('copy', {})
    mapa = []
    for soubor, druh, cid, ikona in o.get('mapa', []):
        if druh == 'cil' and cid not in cile:
            problemy.append(f'mapa: neznámý cíl {cid}')
        if druh == 'karta' and cid not in karty:
            problemy.append(f'mapa: neznámá karta {cid}')
        if ikona:
            presna = [z for z in zmeny.get(cid, ()) if bez_vs(z) == bez_vs(ikona)]
            if not presna:
                problemy.append(f'mapa: {cid} nemá změnu ikony {ikona} (má {" ".join(sorted(zmeny.get(cid, ())))})')
                continue
            ikona = presna[0]
        mapa.append((soubor, druh, cid, ikona))

    # Pokrytí: každý cíl a karta má obrázek (jménem, kopií nebo mapou).
    jmena = {g[0] for g in gen} | set(kopie)
    pokryte = set(jmena) | {m[2] for m in mapa if not m[3]} | set(o.get('skip', []))
    for cid in cile:
        if cid not in pokryte:
            problemy.append(f'cíl bez obrázku: {cid} ({cile[cid]["jmeno"]})')
    for kid in karty:
        if kid not in pokryte:
            problemy.append(f'karta bez obrázku: {kid} ({karty[kid]["nazev"]})')
    for g in gen:
        if g[0] != 'pozadi' and g[0] not in cile and g[0] not in karty and g[0] not in vrstvy and not any(m[0] == g[0] + '.png' for m in mapa):
            problemy.append(f'obrázek {g[0]} nemá cíl, kartu ani řádek v mapě')
    for m in mapa:
        if m[0][:-4] not in jmena:
            problemy.append(f'mapa odkazuje na neexistující obrázek {m[0]}')

    slozka = os.path.join(KOREN, 'obrazky_vstup', oid)
    os.makedirs(slozka, exist_ok=True)
    hotove, pozdeji = [], []
    for soubor, zdroj in kopie.items():
        cil_kopie = os.path.join(slozka, soubor + '.png')
        src = os.path.join(KOREN, 'obrazky_vstup', zdroj)
        if os.path.exists(cil_kopie):
            hotove.append(soubor)
        elif os.path.exists(src):
            shutil.copyfile(src, cil_kopie)
            hotove.append(soubor)
        else:
            pozdeji.append(soubor)

    nazev = etapy[oid]['nazev']
    datum = etapa.get('datum', '')
    seznam = lambda xs: ', '.join(f'`{x}.png`' for x in xs)
    t = [f'# {nazev}: obrázky z ChatGPT', '',
         f'Obec je na trase {datum} Postup je stejný jako u Lhotky a podrobně je popsaný v `grafika.md` v kořeni projektu.', '',
         '1. Založ v ChatGPT nový chat. Do první zprávy nahraj ze Lhotky `obrazky_vstup/lhotka/pozadi.png` a `obrazky_vstup/lhotka/starosta.png` a napiš: `These are style references for all following images. Match their style exactly.`',
         '2. Pak zadávej prompty níže jeden po druhém: napřed scénu, pak postavy, pak věci.',
         '3. Každý obrázek ulož do téhle složky pod jménem z nadpisu.',
         '   Pokud tu soubor s tímhle jménem už leží, nepřepisuj ho. Je to obrázek zkopírovaný z jiné obce.',
         '4. Napiš mi. Převedu je, otestuju a pushnu. Nemusí být všechny najednou, chybějící zůstanou jako emoji.', '']
    if o.get('skip'):
        o['notes'] = o.get('notes', []) + ['Bez obrázku, jako emoji, zůstane: ' + ', '.join(o['skip']) + '.']
    if o.get('notes'):
        t += ['## Poznámky k obci', ''] + [f'- {n}' for n in o['notes']] + ['']
    nove = [g for g in gen if g[1] != 'O']
    opravy = [g for g in gen if g[1] == 'O']
    chybi = [g for g in nove if not os.path.exists(os.path.join(slozka, g[0] + '.png'))]
    mam = [g for g in nove if g not in chybi]
    t += ['## Soubory', '', f'Vygeneruj ({len(chybi)}): ' + (seznam(g[0] for g in chybi) or 'nic, všechno je hotové'), '']
    if mam:
        t += [f'Už máš vygenerované ({len(mam)}): ' + seznam(g[0] for g in mam), '']
    if opravy:
        t += [f'Oprav úpravou ({len(opravy)}): ' + seznam(g[0] for g in opravy) + ', postup je v sekci „Oprava scény“.', '']
    if hotove:
        t += [f'Už jsou ve složce, zkopírované z jiných obcí ({len(hotove)}): ' + seznam(hotove), '']
    if pozdeji:
        t += [f'Doplní se kopií z jiných obcí, až tam budou hotové ({len(pozdeji)}): ' + seznam(pozdeji), '']
    t += ['Prompty jsou jen pro obrázky ke generování.', '']
    skupiny = [('Scéna', 'S'), ('Oprava scény', 'O'), ('Upravená scéna', 'E'), ('Postavy a místa', 'PFM'), ('Zásilky a věci', 'V')]
    for nadpis, druhy in skupiny:
        polozky = [g for g in gen if g[1] in druhy]
        if not polozky:
            continue
        t += [f'## {nadpis}', '']
        if druhy == 'O':
            t += ['Tenhle obrázek už máš, jen se musí opravit. Přilož svůj soubor z téhle složky, pošli prompt a výsledek ulož přes původní soubor. '
                  'Upravené scény níže dělej až z opraveného `pozadi.png`.', '']
        if druhy == 'E':
            t += ['Ke každému z těchhle promptů přilož svůj `pozadi.png` z téhle složky. ChatGPT má změnit jen popsané místo. '
                  'Ze scény se použije jen výřez kolem něj, a ten musí navázat na původní obrázek.', '']
        for jm, druh, popis in polozky:
            t += [f'### {jm}.png', '']
            # Upravená scéna může vycházet z jiné upravené scény: popis začíná „@soubor.png “.
            if druh == 'E' and popis.startswith('@'):
                zaklad, popis = popis[1:].split(' ', 1)
                t += [f'Tady přilož `{zaklad}` z téhle složky, ne `pozadi.png`.', '']
            t += ['```', prompt(druh, popis), '```', '']
    with open(os.path.join(slozka, 'prompty.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(t).rstrip() + '\n')
    for jmeno, radky, hlavicka in (('kopie.csv', [(k + '.png', v) for k, v in kopie.items()], 'soubor;zdroj'),
                                   ('mapa.csv', mapa, 'soubor;druh;id;ikona'),
                                   ('vyrez.csv', o.get('vyrez', []), 'soubor;x1;y1;x2;y2')):
        cesta = os.path.join(slozka, jmeno)
        if radky:
            with open(cesta, 'w', encoding='utf-8') as f:
                f.write(hlavicka + '\n' + ''.join(';'.join(r) + '\n' for r in radky))
        elif os.path.exists(cesta):
            os.remove(cesta)
    print(f'{oid}: {len(chybi)} ke generování, {len(hotove)} zkopírováno, {len(pozdeji)} později, mapa {len(mapa)}'
          + ('' if not problemy else '\n  ! ' + '\n  ! '.join(problemy)))
    return len(chybi)


celkem = 0
for modul in sys.argv[2:]:
    for o in importlib.import_module(modul).OBCE:
        celkem += zpracuj(o)
print('celkem zbývá vygenerovat:', celkem)
