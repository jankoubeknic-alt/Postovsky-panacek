# Spočítá statistiky celé hry a zapíše je do data/hra.csv (klíč dekujeme_statistiky), ukážou se na stránce s poděkováním.
# Obrázky z ChatGPT počítá podle obsahu, takže kopie mezi obcemi se počítají jednou. „Namalováno“ jsou všechny
# obrázky v obrazky_vstup včetně vyřazených ve spatne/, „ve hře“ jsou převedené webp v data/*/obrazky a data/obrazky.
# Spusť po každém převodu obrázků:  python3 nastroje/statistiky.py
import glob, hashlib, os

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(KOREN)


def otisky(vzor):
    return {hashlib.md5(open(p, 'rb').read()).hexdigest() for p in glob.glob(vzor, recursive=True)}


def radky(cesta):
    with open(cesta, encoding='utf-8') as f:
        return max(0, sum(1 for r in f if r.strip() and not r.startswith('#')) - 1)


def cislo(n):
    return f'{n:,}'.replace(',', ' ')


obce = [d for d in sorted(glob.glob('data/*/etapa.csv'))]
slozky = [os.path.dirname(d) for d in obce]
karty = sum(radky(f'{s}/karty.csv') for s in slozky)
cile = sum(radky(f'{s}/cile.csv') for s in slozky)
reakce = sum(radky(f'{s}/kombinace.csv') for s in slozky)
namalovano = len(otisky('obrazky_vstup/**/*.png'))
ve_hre = len(otisky('data/*/obrazky/*.webp') | otisky('data/obrazky/*.webp'))
text = (f'Na trase je {cislo(len(obce))} obcí, {cislo(karty)} zásilek a věcí, {cislo(cile)} lidí a míst a {cislo(reakce)} reakcí. '
        f'ChatGPT pro hru namaloval {cislo(namalovano)} obrázků a {cislo(ve_hre)} z nich ve hře zůstalo.')

cesta = 'data/hra.csv'
with open(cesta, encoding='utf-8') as f:
    obsah = [r.rstrip('\n') for r in f]
obsah = [r for r in obsah if not r.startswith('dekujeme_statistiky;')]
obsah.append(f'dekujeme_statistiky;{text}')
with open(cesta, 'w', encoding='utf-8') as f:
    f.write('\n'.join(obsah) + '\n')
print(text)
