# Obrázky, které se recyklují napříč obcemi (cesta od obrazky_vstup).
OBALKA = 'krakonosov/dopis_uhlir.png'      # obyčejná krémová obálka se známkou
VRBA = 'lhotka/vrbuv_dopis.png'            # Vrbův dopis
RUZOVA = 'lhotka/dopis.png'                # růžová obálka se srdíčkem
POHLED_DOMA = 'krakonosov/pohled_poutnik.png'
POHLED_SVET = 'lhotka/pohled.png'
BALIK = 'lhotka/balik.png'
NOVINY = 'hluchov/noviny.png'
TELEGRAM = 'hluchov/telegram.png'
CHLEBA = 'krakonosov/chleba.png'
LISTINA = 'spacov/vymer.png'               # úřední listina s pečetí
KREJCAR = 'kramarov/krejcar.png'
SYR = 'mysi/syr.png'
BURT = 'skakalov/burt.png'
SVICKY = 'hluchov/svicky.png'
BRILE = 'lhotka/brile.png'
PRSTEN = 'dlouha/prsten.png'
KLIC = 'cylindrov/klic.png'
KOST = 'cylindrov/kost.png'
KNIHA = 'faust/ucebnice.png'
NOTY = 'lazne/noty.png'
ZEBRIK = 'pozpatkov/zebrik.png'
KONIK = 'jeziskova/darek_tonik.png'
SANKY = 'jeziskova/darek_pepik.png'
SLEPICE = 'holubnik/kvocna.png'
CEDULKA = 'kolacov/jm_deda.png'
MLEKO = 'holubnik/mleko.png'


def O(id, gen, notes=(), copy=None, mapa=(), skip=(), vyrez=()):
    return {'id': id, 'gen': gen, 'notes': list(notes), 'copy': copy or {}, 'mapa': list(mapa), 'skip': list(skip), 'vyrez': list(vyrez)}
