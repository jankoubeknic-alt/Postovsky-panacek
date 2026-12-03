# Pošta o půlnoci: obrázky z ChatGPT

Obec je na trase 24. II. Postup je stejný jako u Lhotky a podrobně je popsaný v `grafika.md` v kořeni projektu.

1. Založ v ChatGPT nový chat. Do první zprávy nahraj ze Lhotky `obrazky_vstup/lhotka/pozadi.png` a `obrazky_vstup/lhotka/starosta.png` a napiš: `These are style references for all following images. Match their style exactly.`
2. Pak zadávej prompty níže jeden po druhém: napřed scénu, pak postavy, pak věci.
3. Každý obrázek ulož do téhle složky pod jménem z nadpisu.
   Pokud tu soubor s tímhle jménem už leží, nepřepisuj ho. Je to obrázek zkopírovaný z jiné obce.
4. Napiš mi. Převedu je, otestuju a pushnu. Nemusí být všechny najednou, chybějící zůstanou jako emoji.

## Poznámky k obci

- Noc na poště je ve hře zvláštní vrstva, ve scéně je ves ve dne. Noc má vlastní obrázek `noc.png`, je to druhá scéna stejného formátu (vnitřek pošty).
- Mariášky na stole dělej úpravou `noc.png`, ne `pozadi.png`.

## Soubory

Vygeneruj (0): nic, všechno je hotové

Už máš vygenerované (15): `pozadi.png`, `posta.png`, `pekarova.png`, `mlynska.png`, `prednosta.png`, `kantorova.png`, `hospodska.png`, `pasacka.png`, `pecetitko.png`, `obalka.png`, `znamka.png`, `karty_mariasove.png`, `noc.png`, `mariasky.png`, `pohled_pasacka.png`

Už jsou ve složce, zkopírované z jiných obcí (3): `dopis_prednosta.png`, `dopis_bez_adresy.png`, `vrbuv_dopis.png`

Prompty jsou jen pro obrázky ke generování.

## Scéna

### pozadi.png

```
Create an image in portrait orientation, aspect ratio 2:3.
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. No text, no letters, no numbers, no signature, no frame.
Scene: Poštovice by day in winter, seen from slightly above like a stage set. A road with a little bus winds through the village. Layout: at about 22 % in the centre the post office; at about 38 % on the left a bakery by the road; at about 38 % on the right a mill by a river; at about 47 % in the centre the village green; at about 60 % on the left a school with a garden; at about 60 % on the right an inn; at the bottom (about 77 %) a pasture with a fence.
No people and no animals anywhere. Keep the top and bottom edges calm, they will be cropped.
```

### noc.png

```
Create an image in portrait orientation, aspect ratio 2:3.
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. No text, no letters, no numbers, no signature, no frame.
Scene: inside the small village post office of Poštovice at night, seen from the front like a stage set. Dark wooden walls and a plank floor, the only light is a warm oil lamp hanging from the ceiling at about 33 % in the centre. Cosy and a little magical. Layout: at the top (about 15 %) in the centre a small window with the snowy night village and stars outside; on the left and on the right at about 44 % tall wooden shelves with pigeonholes full of letters; across the middle at about 62 % a long wooden sorting table covered with piles of letters and envelopes, an old postal scale and a rubber stamp; a little stove in the lower left corner.
No people and no animals anywhere. Keep the top and bottom edges calm, they will be cropped.
```

## Upravená scéna

Ke každému z těchhle promptů přilož svůj `pozadi.png` z téhle složky. ChatGPT má změnit jen popsané místo. Ze scény se použije jen výřez kolem něj, a ten musí navázat na původní obrázek.

### mariasky.png

Tady přilož `noc.png` z téhle složky, ne `pozadi.png`.

```
Edit the attached picture. Keep everything exactly the same: the composition, the style, the colours, the light and the position and size of every object. Change only this: the piles of letters on the sorting table are replaced by two decks of old Czech playing cards spread out in a game. Everything else stays as it is.
Keep the same portrait size and aspect ratio. No people and no animals. No text, no letters, no numbers, no signature, no frame.
```

## Postavy a místa

### posta.png

```
Create a square image (1:1).
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. No text, no letters, no numbers, no signature, no frame.
One object or place, centred, the whole object inside the central circle of the picture (it will be cut into a circle). Plain flat off-white background (#F2F3EC), no scenery.
Object: a small village post office with a horn sign and a mailbox by the door.
```

### pekarova.png

```
Create a square image (1:1).
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. No text, no letters, no numbers, no signature, no frame.
Head-and-shoulders portrait facing the viewer, centred, the whole head inside the central circle of the picture (it will be cut into a circle). Plain flat off-white background (#F2F3EC), no scenery.
Character: Maruška from the bakery, a plump rosy young woman with dark brown hair in one thick plait, a white baker's apron and a little flour on her cheek, holding a braided loaf.
```

### mlynska.png

```
Create a square image (1:1).
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. No text, no letters, no numbers, no signature, no frame.
Head-and-shoulders portrait facing the viewer, centred, the whole head inside the central circle of the picture (it will be cut into a circle). Plain flat off-white background (#F2F3EC), no scenery.
Character: Maruška from the mill, a tall thin young woman with red hair under a blue headscarf and freckles, carrying a small sack of flour on her shoulder.
```

### prednosta.png

```
Create a square image (1:1).
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. No text, no letters, no numbers, no signature, no frame.
Head-and-shoulders portrait facing the viewer, centred, the whole head inside the central circle of the picture (it will be cut into a circle). Plain flat off-white background (#F2F3EC), no scenery.
Character: the postmaster in a dark postal uniform with a cap, puzzled, holding a magnifying glass.
```

### kantorova.png

```
Create a square image (1:1).
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. No text, no letters, no numbers, no signature, no frame.
Head-and-shoulders portrait facing the viewer, centred, the whole head inside the central circle of the picture (it will be cut into a circle). Plain flat off-white background (#F2F3EC), no scenery.
Character: Maruška the teacher's daughter, with glasses and a book under her arm.
```

### hospodska.png

```
Create a square image (1:1).
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. No text, no letters, no numbers, no signature, no frame.
Head-and-shoulders portrait facing the viewer, centred, the whole head inside the central circle of the picture (it will be cut into a circle). Plain flat off-white background (#F2F3EC), no scenery.
Character: Maruška from the inn, a blonde young woman with a tray of mugs.
```

### pasacka.png

```
Create a square image (1:1).
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. No text, no letters, no numbers, no signature, no frame.
Head-and-shoulders portrait facing the viewer, centred, the whole head inside the central circle of the picture (it will be cut into a circle). Plain flat off-white background (#F2F3EC), no scenery.
Character: Maruška the little goose girl, about ten, with a willow switch.
```

### pecetitko.png

```
Create a square image (1:1).
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. No text, no letters, no numbers, no signature, no frame.
Centred composition, the whole figure or group inside the central circle of the picture (it will be cut into a circle). Plain flat off-white background (#F2F3EC), no scenery.
Character: Pečetítko, a tiny old post goblin with a long white beard, a red cap and a wax seal stamp as big as himself.
```

### obalka.png

```
Create a square image (1:1).
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. No text, no letters, no numbers, no signature, no frame.
Centred composition, the whole figure or group inside the central circle of the picture (it will be cut into a circle). Plain flat off-white background (#F2F3EC), no scenery.
Character: Obálka, a tiny post goblin wearing a folded envelope as a coat, cheeky.
```

### znamka.png

```
Create a square image (1:1).
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour, a small Czech village around 1930. Not photorealistic, not 3D, not anime. No text, no letters, no numbers, no signature, no frame.
Centred composition, the whole figure or group inside the central circle of the picture (it will be cut into a circle). Plain flat off-white background (#F2F3EC), no scenery.
Character: Známka, a tiny post fairy girl with wings made of postage stamps with perforated edges.
```

## Zásilky a věci

### karty_mariasove.png

```
Create a square image (1:1).
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour. Not photorealistic, not 3D. No text, no letters, no numbers, no signature, no frame.
One single object, centred, seen slightly from above, filling about 70 % of the picture, plain flat off-white background (#F2F3EC), a small soft shadow under it, nothing else.
Object: two decks of old Czech playing cards tied with string, no letters.
```

### pohled_pasacka.png

```
Create a square image (1:1).
Style: hand-painted picture-book illustration for a cozy mobile card game, gouache and watercolour on textured paper, soft dark-brown ink outlines, warm summer palette (ochre, brick red, sage green, cream, sky blue), rounded friendly shapes, gentle humour. Not photorealistic, not 3D. No text, no letters, no numbers, no signature, no frame.
One single object, centred, seen slightly from above, filling about 70 % of the picture, plain flat off-white background (#F2F3EC), a small soft shadow under it, nothing else.
Object: a picture postcard lying slightly tilted, one corner slightly bent, a white border, showing a painted view of old army barracks behind a brick fortress wall with a flag. No letters, no writing.
```
