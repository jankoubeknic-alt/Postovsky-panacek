# Spočítá statistiky celé hry (obce, zásilky, lidé a místa, reakce do alba, obrázky) a zapíše je do data/hra.csv (klíč dekujeme_statistiky), ukážou se na stránce s poděkováním.
# Obrázky z ChatGPT počítá podle obsahu, takže kopie mezi obcemi se počítají jednou. „Namalováno“ jsou všechny
# obrázky v obrazky_vstup včetně vyřazených ve spatne/, „ve hře“ jsou zdrojové obrázky, na které odkazuje některé obrazky.csv
# (jeden obrázek rozřezaný na víc výřezů se počítá jednou), a obrázek poděkování.
# Spusť po každém převodu obrázků:  python3 nastroje/statistiky.py
import csv, glob, hashlib, os

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(KOREN)


def otisky(vzor):
    return {hashlib.md5(open(p, 'rb').read()).hexdigest() for p in glob.glob(vzor, recursive=True)}


def cislo(n):
    return f'{n:,}'.replace(',', ' ')


def tabulka(cesta):
    with open(cesta, encoding='utf-8') as f:
        return list(csv.DictReader([r for r in f if r.strip() and not r.lstrip().startswith('#')], delimiter=';'))


obce = [d for d in sorted(glob.glob('data/*/etapa.csv'))]
slozky = [os.path.dirname(d) for d in obce]
karty = cile = reakce = 0
for s in slozky:
    pribeh = {k['id'] for k in tabulka(f'{s}/karty.csv') if k.get('druh') == 'pribeh'}
    # Zásilky a věci bez příběhové karty (Vrbův dopis se počítá jen v počtu obcí).
    karty += sum(1 for k in tabulka(f'{s}/karty.csv') if k['id'] not in pribeh)
    # Lidé a místa: stejné jméno v jedné obci (pět řad šlépějí, dvanáct políček) jen jednou.
    cile += len({c['jmeno'] for c in tabulka(f'{s}/cile.csv')})
    # Reakce do alba: stejné pravidlo jako jeObjevitelne v hra.js.
    reakce += sum(1 for p in tabulka(f'{s}/kombinace.csv')
                  if p['karta'] not in ('*', '?', 'napoveda') and p['cil'] != '*' and p['karta'] not in pribeh)
namalovano = len(otisky('obrazky_vstup/**/*.png'))
pouzite = set()
for csv_obce in glob.glob('data/*/obrazky.csv'):
    obec = csv_obce.split(os.sep)[1]
    with open(csv_obce, encoding='utf-8') as f:
        for radek in f:
            bunky = radek.strip().split(';')
            if len(bunky) < 4 or radek.startswith('#') or bunky[0] == 'druh' or not bunky[3].endswith('.webp'):
                continue
            soubor = bunky[3]
            zdroj_obec = soubor.split('/')[1] if soubor.startswith('../') else obec
            png = f'obrazky_vstup/{zdroj_obec}/{os.path.splitext(os.path.basename(soubor))[0]}.png'
            if os.path.exists(png):
                pouzite.add(png)
pouzite |= set(glob.glob('obrazky_vstup/zaver/*.png'))
ve_hre = len({hashlib.md5(open(p, 'rb').read()).hexdigest() for p in pouzite})
text = (f'Na trase je {cislo(len(obce))} obcí, {cislo(karty)} zásilek a věcí, {cislo(cile)} lidí a míst a v albech {cislo(reakce)} reakcí k objevení. '
        f'ChatGPT pro hru namaloval {cislo(namalovano)} obrázků a {cislo(ve_hre)} z nich ve hře zůstalo.')

cesta = 'data/hra.csv'
with open(cesta, encoding='utf-8') as f:
    obsah = [r.rstrip('\n') for r in f]
obsah = [r for r in obsah if not r.startswith('dekujeme_statistiky;')]
obsah.append(f'dekujeme_statistiky;{text}')
with open(cesta, 'w', encoding='utf-8') as f:
    f.write('\n'.join(obsah) + '\n')
print(text)
