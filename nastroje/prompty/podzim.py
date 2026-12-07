from spolecne import *

OBCE = [
O('trirec', [
  ('pozadi', 'S', """Scene: the restaurant of a small railway station in Třířečí, where three regions meet, on an autumn morning, seen from slightly above like a stage set.
Long wooden tables with benches fill the room. Through big windows at the back you see the platform and three wooden signposts pointing three ways (blank boards).
Layout: three rows of places along the left and the middle of the room (at about 27 %, 50 % and 73 % of the height), the serving counter at the top right, the station master's door with a railway lamp at about 62 % on the right."""),
  ('hanak', 'P', 'a stout farmer from the Haná plains in a dark blue embroidered waistcoat and a round felt hat, sturdy and slow, a sack over his shoulder.'),
  ('holcicka', 'P', 'a small village girl with plaits and a red ribbon, a little basket on her arm, curious big eyes.'),
  ('hostinska', 'P', 'the station innkeeper, a busy woman with rolled-up sleeves and a white apron, a tray of coffee cups in her hands.'),
  ('ogar', 'P', 'a young coal miner from Ostrava, a helmet with a lamp, a sooty face, homesick but cheerful.'),
  ('havir', 'P', 'an old coal miner with a grey moustache, a miner\'s cap and a pipe, wise and calm.'),
  ('baca', 'P', 'a Wallachian shepherd (bača) with a wide belt, a broad-brimmed hat and a long shepherd\'s axe, a grey beard.'),
  ('valach', 'P', 'a young Wallachian sheep herder in a white linen shirt and a sheepskin vest, holding a small lamb.'),
  ('vypravci', 'P', 'the station master in a dark railway uniform and a red cap, a signal paddle in his hand and a pocket watch.'),
  ('pytel', 'V', 'a heavy jute sack full of potatoes, a little soil falling out at the bottom.'),
  ('frgal', 'V', 'a big flat round Wallachian pie (frgál) with pear jam and crumble, golden crust.'),
  ('dopis_jura', 'V', 'a picture postcard lying slightly tilted, one corner slightly bent, a white border, showing a painted view of a small wooden Wallachian church with a shingled roof and a shingled tower among green hills. No letters, no writing.'),
 ], copy={'dopis_ogar': OBALKA, 'dopis_baca': OBALKA, 'kosik': 'mesickov/jablka.png'}),

O('cylindrov', [
  ('pozadi', 'S', """Scene: Cylindrov, a village on an autumn evening before a magic show, seen from slightly above like a stage set. Layout:
- at about 23 % in the centre, a colourful magician's wagon with a small wooden stage and a curtain;
- at about 30 % on the left, a small church; at about 30 % on the right, a house with a tall chimney;
- in the middle (about 47 %), an empty village green with trampled grass;
- at about 52 % on the left, a grandmother's cottage with flowers in the windows; at about 52 % on the right, a stone well;
- at about 75 % on the left, a dog kennel; at about 75 % on the right, a brook running across the corner with no footbridge."""),
  ('kouzelnik', 'P', 'Pokustón, a tall thin travelling magician in a dark blue cloak with silver stars, a pointed grey beard, bare-headed and worried because he lost his top hat.'),
  ('farar', 'P', 'the village priest, a round kind man in a black cassock with a white collar, holding a ladle as if he just left the soup.'),
  ('kominik', 'P', 'a chimney sweep with a sooty face and a black cap, a brush on his shoulder, a goose wing tucked in his belt.'),
  ('klobouk', 'M', 'a black magician\'s top hat lying on the grass, two white rabbits peeking out of it, little sparkles of magic around.'),
  ('babicka', 'P', 'an old grandmother seamstress with a pincushion on her wrist and a needle and red thread, glasses on her nose.'),
  ('tonda', 'P', 'Tonda, a lively boy of about nine with tousled hair and patched trousers, an old rusty key in his hand.'),
  ('potok', 'M', 'a small brook with round stones and reeds, clear water, no bridge.'),
  ('hulka', 'V', 'a black magic wand with a white tip.'),
  ('pulka', 'V', 'exactly one half of a black magic wand with a white tip, cleanly broken.'),
  ('lzice', 'V', 'a big old metal soup spoon.'),
  ('kytka', 'V', 'a single red tulip.'),
  ('nitka', 'V', 'a wooden spool of red thread.'),
  ('kridlo', 'V', 'a black, sooty goose wing used as a brush.'),
  ('mydlo', 'V', 'a bar of pink scented soap with a few bubbles.'),
  ('klic', 'V', 'an old rusty iron key with a big ring.'),
  ('mic', 'V', 'an old brown leather football with stitches.'),
  ('kost', 'V', 'a big white dog bone.'),
  ('host', 'V', 'a tiny polite gentleman in a bowler hat and a dark suit, as small as a toy, lifting his hat.'),
  ('most', 'V', 'a small arched stone bridge, small enough to fit in a bag.'),
  ('most_stoji', 'E', 'a small arched stone bridge now crosses the brook at the bottom right, built of the same warm stones as the rocks around, so people can walk over it. Everything else stays as it is.'),
 ], notes=['Pes Punťa je stejný pes jako v Lhotce, obrázek je zkopírovaný.'],
 copy={'pes': 'lhotka/pes.png', 'svice': SVICKY},
 vyrez=[('most_stoji.png', '52', '68', '100', '100')]),

O('spacov', [
  ('pozadi', 'S', """Scene: Spáčov under the Blaník mountain on an autumn day, seen from slightly above like a stage set. Layout:
- the top half: the forested Blaník hill; at about 20 % in the centre an old guard\'s stone seat by a huge grey rock face, and at about 40 % in the centre the rock face itself, closed and mossy (it will open later in the game);
- at about 57 % on the left, the municipal office; at about 57 % on the right, a farmyard with flattened fields;
- at about 78 % on the left, the bride\'s cottage with a wreath on the door; at about 78 % on the right, a village inn."""),
  ('otevreno', 'E', 'the huge grey rock face behind the old guard\'s stone seat opens: a tall arched dark gate appears in the rock, with a warm golden glow and the tips of knights\' banners inside. Everything else stays as it is.'),
  ('strazce', 'P', 'the old guardian of the mountain: a grey-bearded man in old chainmail and a hood, a round shield with a red cross, sleepy but stern.'),
  ('rytiri', 'F', 'a group of old Czech knights on horses in chainmail, riding out of a glowing opening in the mountain, banners with St Wenceslas eagle (no letters).'),
  ('deti', 'F', 'four village children holding up a big sheet of paper with crayon drawings, hopeful faces.'),
  ('starosta', 'P', 'the mayor, a worried thin man in a black coat and a top hat, nervously holding his hat.'),
  ('sedlak', 'P', 'a farmer in a straw hat, sad, looking at hail-damaged ears of grain in his hand.'),
  ('nevesta', 'P', 'a young bride in a Czech folk wedding costume with a flower wreath, eyes full of tears.'),
  ('hostinsky', 'P', 'the innkeeper, a broad man with a big moustache and a green apron, a beer mug in hand.'),
  ('vymer', 'V', 'an official document on thick paper, folded once, neat rows of tiny grey scribbles (no readable text), a round red wax seal at the bottom.'),
  ('prosba', 'V', 'a sheet of paper covered with colourful crayon drawings of knights on horses and a mountain, no letters.'),
 ], copy={'kroupy': OBALKA, 'zruseni': RUZOVA, 'pohled': 'hlinov/pohled_lazebnik.png'},
 mapa=[('vymer.png', 'karta', 'listina_dan', ''), ('vymer.png', 'karta', 'listina_uroda', ''), ('vymer.png', 'karta', 'listina_svatba', '')],
 vyrez=[('otevreno.png', '20', '0', '82', '36')]),

O('bezvetri', [
  ('pozadi', 'S', """Scene: Bezvětří, a village where the wind has not blown for half a year, on a still autumn day, seen from slightly above like a stage set. Smoke rises straight up from the chimneys, nothing moves.
Layout: at about 18 % slightly left of centre a church spire with a weathercock; at about 35 % on the right a windmill on a hill with torn, holey sails; at about 42 % on the left the municipal office; at about 58 % in the middle a washing line with wet, hanging laundry; at about 75 % on the left a grassy hill for flying kites."""),
  ('lopatky', 'E', 'the windmill on the hill on the right has new sails: four whole sails covered with fresh cream canvas, neatly stretched on their wooden frames, no holes and no torn pieces. Everything else stays as it is.'),
  ('kohout', 'M', 'a copper weathercock on top of a church spire, motionless, a little dusty.'),
  ('mlynar', 'P', 'Lopatka the miller, a floury man with a flat cap, looking sadly at the motionless sails of his mill.'),
  ('starosta', 'P', 'the mayor in a black coat and a top hat, fanning himself with a sheet of paper, sweaty in the still air.'),
  ('pradlena', 'P', 'Máňa the laundress, a strong young woman with red hair under a headscarf, holding a dripping wet sheet.'),
  ('deti', 'F', 'three children holding a paper kite that just hangs down, disappointed faces.'),
  ('vitr', 'V', 'a cardboard box tied with string, its lid bulging and lifting, small gusts of wind and leaves swirling out of the gap.'),
  ('plachta', 'V', 'a thick roll of strong canvas tied with rope.'),
  ('drak', 'V', 'a colourful paper kite with a long tail of bows.'),
 ], copy={'dopis': OBALKA},
 vyrez=[('lopatky.png', '62', '4', '98', '34')]),

O('kolacov', [
  ('pozadi', 'S', """Scene: inside a farmhouse living room in Koláčov during the village feast, seen from slightly above like a stage set. A green tiled stove on the left, a window with geraniums on the right, a long table with a white tablecloth across the middle and a big plate of round Czech koláče on it. Wooden floor, a holy picture and a clock on the wall.
Layout: the upper quarter is free wall (guests will stand there), the chairs stand in a row along the table at about 52 % of the height, the hostess\'s place at the bottom centre."""),
  ('deda', 'P', 'an old grandfather with white hair and a moustache, a festive dark waistcoat, a little grumpy.'),
  ('teta', 'P', 'Aunt Bára, a grandmother of about sixty-five, plump and cheerful, grey hair in a bun under a plain dark blue headscarf with small white dots, small round wire glasses, a festive black dress with a white lace collar and a dark embroidered Sunday apron. No flowered headscarf, no flour, no tray.'),
  ('stryc', 'P', 'Uncle Lojza, a bearded man in his Sunday jacket, a cheeky grin.'),
  ('kmotr', 'P', 'Godfather Vavřinec, a dignified old gentleman in a black top hat and a frock coat, a little stiff.'),
  ('zidle1', 'M', 'an empty wooden kitchen chair with a carved backrest and a small cushion.'),
  ('hospodyne', 'P', 'the hostess, a busy woman with flour on her hands and a tray of fresh koláče, flushed from baking.'),
  ('jm_deda', 'V', 'a small folded paper place card standing like a tent, with a painted flower border, completely blank.'),
 ], copy={'dopis_teta': OBALKA, 'dopis_kmotr': OBALKA},
 mapa=[('zidle1.png', 'cil', 'zidle2', ''), ('zidle1.png', 'cil', 'zidle3', ''), ('zidle1.png', 'cil', 'zidle4', '')]
      + [(f'{osoba}.png', 'cil', f'zidle{i}', ikona) for i in range(1, 5)
         for osoba, ikona in (('deda', '👴'), ('teta', '👵'), ('stryc', '🧔'), ('kmotr', '🎩'))]
      + [('zidle1.png', 'cil', f'zidle{i}', '🪑') for i in range(1, 5)]
      + [('jm_deda.png', 'karta', k, '') for k in ('jm_teta', 'jm_stryc', 'jm_kmotr')],
 notes=['Teta Bára je babička a host, hospodyně je mladší a peče. Nesmí vypadat jako jedna osoba.', 'Židle mají jeden obrázek. Když si na židli někdo sedne, ukáže se jeho portrét, takže varianty se negenerují.', 'Jmenovky hostů mají jeden obrázek pro všechny čtyři.']),

O('mlhov', [
  ('pozadi', 'S', """Scene: an empty meadow behind a dark forest near Mlhov on a quiet October afternoon, seen from slightly above. An old stone wayside cross, a dirt road that ends in the grass and leads nowhere, a few old fruit trees, soft autumn light. There is no village at all, only the meadow.
Keep the whole middle open meadow, a misty village will appear in it in edited versions of this picture."""),
  ('opar', 'E', 'a light pale mist now lies over the meadow and in it you can just make out faint, pale outlines of old houses, like a half-remembered village: a small post office in the centre at about 22 % of the height, a cottage on the left at about 36 % and a smithy with a chimney on the right at about 38 %. The stone cross, the road and the fruit trees stay where they are.'),
  ('ves', 'E', 'thick bluish fog now fills the meadow and in it stands a whole quiet old village from 1910, pale, bluish and ghostly as if made of mist: a small old post office with a horn sign in the centre at about 22 % of the height, a widow\'s cottage on the left at about 36 %, a smithy with a chimney on the right at about 38 %, a little well in the centre at about 52 % and a few more houses behind them; the road now leads into the village. The stone cross and the fruit trees stay where they are.'),
  ('vavrinec', 'P', 'the ghost of Vavřinec, an old postman from 1910, translucent and bluish, a peaked postal cap and a leather bag, a gentle tired smile.'),
  ('klara', 'P', 'the ghost of widow Klára from 1910, translucent and bluish, grey hair in a bun, a dark dress with a lace collar, waiting.'),
  ('kovar', 'P', 'the ghost of blacksmith Brabec from 1910, translucent and bluish, a leather apron and a big moustache.'),
  ('rozarka', 'P', 'the ghost of Rozárka, a little girl from 1910, translucent and bluish, plaits and a pinafore, curious.'),
  ('pastyr', 'P', 'old shepherd Matěj, a weathered man with a white beard, a wide hat and a shepherd\'s crook, a sheepskin coat.'),
  ('lucerna', 'M', 'an old brass post lantern with a candle, glowing warmly in the mist.'),
  ('sirky', 'V', 'an old matchbox, half open, with a few matches.'),
  ('dopis_klara', 'V', 'an old yellowed envelope from America with a foreign stamp and a round postmark, neat lines of handwriting (no readable letters).'),
  ('pohled', 'V', 'a picture postcard lying slightly tilted, one corner slightly bent, a white border, showing an old-fashioned picture from about 1910 of a cute puppy with a red bow. No letters, no writing.'),
  ('dopis_vnuk', 'V', 'a small old envelope, yellowed with age, tied with a faded blue ribbon.'),
 ], copy={'zakazka': LISTINA, 'vrbuv_dopis': VRBA},
 notes=['Mlha jsou dvě upravené celé scény: `opar.png` (slabý opar s obrysy domů) a `ves.png` (hustá modravá mlha a celá ves z roku 1910). Domy musí stát tam, kde jsou duchové: pošta nahoře uprostřed, chalupa vlevo, kovárna vpravo.']),

O('vylovice', [
  ('pozadi', 'S', """Scene: Výlovice during the autumn fish harvest, seen from slightly above like a stage set. Three fishponds lie in steps one below another, from the upper left down to the lower right, joined by dams with old oaks and wooden sluice gates.
Layout: the upper pond at about 23 % on the left, the middle pond at about 42 % in the centre, the lower pond at about 60 % on the right; the fish warden\'s hut at about 23 % on the right; a merchant\'s cart at about 60 % on the left; at the bottom a river and the village with an inn on the left, a church in the middle and a bench by the dam on the right."""),
  ('rybnik', 'M', 'a calm fishpond full of water up to the dam, reeds at the edge, a wooden sluice gate.'),
  ('rybnik_tece', 'M', 'a fishpond with its wooden sluice gate pulled open, water rushing out through the gate into a channel below the dam, the water level going down and a muddy edge showing.'),
  ('rybnik_vyloveny', 'M', 'a fishpond after the fish harvest, almost drained, only shallow water and mud, a fishing net hung to dry on poles by the dam and a few empty wooden tubs, no fish.'),
  ('horni_mala', 'E', 'the water in all three fishponds has been let out to about a third. In each pond the water has shrunk to a smaller pool in the middle, surrounded by a wide band of wet brown mud along the banks, and the reeds now stand on the mud. The dams, the wooden sluice gates, the trees, the hut, the cart and the village stay exactly as they are.'),
  ('horni_prazdny', 'E', 'all three fishponds are drained. Where the water was, show a wet brown muddy pond bottom with a narrow trickle of water running through the middle towards the sluice gate and a few small shallow puddles. The reeds stand on the mud. The dams, the wooden sluice gates, the trees, the hut, the cart and the village stay exactly as they are.'),
  ('porybny', 'P', 'the fish warden, a big weathered old man with a full bushy grey beard, in rubber waders and a green felt hat, a fishing net over his shoulder.'),
  ('kupec', 'P', 'a fish merchant from town, a thin tall man with a long narrow face, clean-shaven with no moustache, a pince-nez on his sharp nose, in a checked suit and a bowler hat, a notebook and a pencil.'),
  ('hospodsky', 'P', 'the village innkeeper, a jolly round man with a white apron and a beer mug.'),
  ('farar', 'P', 'the parish priest, an elderly man in a black cassock, hands folded, looking forward to fish on Friday.'),
  ('cekat', 'M', 'a wooden bench on a dam with a big old pocket watch lying on it.'),
  ('sit', 'V', 'a big rolled fishing net with cork floats.'),
  ('kapr', 'V', 'a big golden-brown carp.'),
  ('stika', 'V', 'a long green pike with sharp teeth.'),
  ('lin', 'V', 'a golden-green tench with small red eyes.'),
 ], copy={'dopis_kupec': OBALKA, 'dopis_farar': OBALKA,
       'prostredni_mala': 'vylovice/horni_mala.png', 'dolni_mala': 'vylovice/horni_mala.png',
       'prostredni_prazdny': 'vylovice/horni_prazdny.png', 'dolni_prazdny': 'vylovice/horni_prazdny.png'},
 vyrez=[(f'{r}_{h}.png',) + v for h in ('mala', 'prazdny') for r, v in (('horni', ('0', '13', '33', '24')), ('prostredni', ('2', '24', '80', '39')), ('dolni', ('36', '39', '100', '57')))],
 mapa=[('rybnik.png', 'cil', r, '') for r in ('horni', 'prostredni', 'dolni')]
      + [('rybnik_tece.png', 'cil', r, '🌊') for r in ('horni', 'prostredni', 'dolni')]
      + [('rybnik_vyloveny.png', 'cil', r, '🐟') for r in ('horni', 'prostredni', 'dolni')],
 notes=['Tři rybníky mají společné obrázky: plný se zavřeným stavidlem, s otevřeným stavidlem, kterým voda odtéká, a vylovený.',
        'Hladinu ukazuje i scéna: horni_mala.png má všechny tři rybníky s nízkou vodou, horni_prazdny.png všechny vypuštěné. Hra z nich vyřízne každý rybník zvlášť (kopie prostredni_* a dolni_* se vytvoří samy).',
        'Porybný, kupec a hospodský se nesmí podobat: porybný starý se šedivým plnovousem, kupec hubený a oholený, hospodský kulatý s knírem.']),

O('strachov', [
  ('pozadi', 'S', """Scene: Strachov castle shown in cross-section like a doll\'s house, on an autumn evening. Layout:
- at about 27 % on the left, the knights\' hall with banners and a long table;
- at about 27 % on the right, a small castle chapel with a stained glass window;
- in the middle (about 48 %), the castle courtyard with a well;
- at about 73 % on the left, a vaulted cellar with barrels and cobwebs;
- at about 73 % on the right, the castle gate with a drawbridge.
Cosy rather than scary."""),
  ('rytir', 'P', 'a shy headless knight in shining silver armour with a red tabard showing a white lion and a red cape, groping around with both arms stretched out in front of him like a blind man, only the empty round neck opening of his armour on top. No head anywhere: no head under his arm, no helmet in his hands, nothing above his shoulders.'),
  ('rytir_hlava', 'P', 'a shy headless knight in old armour, holding his helmeted head under his arm, the head blushing.'),
  ('kastelan', 'P', 'Klíčník the castellan, a bearded man in a green velvet jacket with a huge ring of keys, kind and nervous.'),
  ('sova', 'P', 'Hůhů, a round brown owl with big amber eyes and ear tufts.'),
  ('kocour', 'P', 'Šmouha, a sleek black cat with yellow eyes and a red leather collar with a little golden bell, very pleased with himself, hugging a knight\'s head between his front paws like a ball: a small blushing head with a brown moustache in a silver helmet with the visor up and a red plume.'),
  ('kostlivec', 'F', 'a friendly shy skeleton sitting on a barrel, covering his face with bony hands.'),
  ('belidlo', 'V', 'a cardboard box of washing powder for ghosts, with little sparkles and a picture of a shining white sheet, no letters.'),
  ('dopis_teta', 'V', 'a pale grey-blue envelope with a tartan-patterned stamp, glowing faintly.'),
  ('retezy', 'V', 'a heavy bundle of new iron chains tied with string.'),
  ('hracka', 'V', 'a grey plush toy mouse on a string.'),
  ('hlava', 'V', 'a knight\'s head in a helmet with the visor up, winking and blushing.'),
 ], copy={'dopis_urad': LISTINA, 'vrbuv_dopis': VRBA, 'bilapani': 'hodinov/pani.png', 'kocour_volny': 'kamenice/kocka.png'},
 mapa=[('rytir_hlava.png', 'cil', 'rytir', '⚔️'), ('kocour_volny.png', 'cil', 'kocour', '🐈')],
 notes=['Na začátku má rytířovu hlavu kocour. Rytíř je proto bez hlavy a kocour drží hlavu v tlapkách. Rytíř s hlavou v podpaží a kocour bez hlavy jsou obrázky pro pozdější stav.']),

O('bludickov', [
  ('pozadi', 'S', """Scene: the marshes behind Bludičkov on an autumn evening, seen from slightly above. Dark pools, tufts of grass, peat and mist, a few birches. In the middle (about 57 %) an old pollard willow over a pool. Far away on the horizon at the top, the warm light of a lonely cottage window.
Moody blue-violet evening, but still gentle and picture-book."""),
  ('samota', 'S', """Scene: inside the warm lonely cottage of the gamekeeper's wife behind the marshes, an autumn evening, seen from the front like a stage set. Wooden walls and a plank floor.
Layout: bundles of drying herbs hanging from a ceiling beam across the top; a green tiled stove with a bench on the left; a small window with a lit lantern on the sill on the right at about 30 %; a simple table between them at about 45 %; at the bottom centre (about 78 %) an open door with a glimpse of the misty blue marsh and a plank path outside."""),
  ('svetlo1', 'M', 'a will-o\'-the-wisp, a small floating greenish-golden light with a faint smiling face, hovering over the marsh.'),
  ('hastrman', 'P', 'Šplíchal the water goblin: a green-skinned old man with a dripping green tailcoat, a small top hat, a pipe and webbed fingers, cheeky.'),
  ('vrba', 'M', 'an old hollow pollard willow with a thick trunk and thin branches, standing over dark water.'),
  ('hrnek_dusicka', 'M', 'a small white porcelain cup with a lid, standing on a mossy stone, a soft glow escaping under the lid.'),
  ('hajna', 'P', 'the gamekeeper\'s wife, a sturdy woman in a green shawl, holding up an old lantern.'),
  ('zpet', 'M', 'a narrow plank path across the marsh with a small red lantern on a post.'),
  ('dopis_hastrman', 'V', 'a soggy wet envelope with water drops and a bit of duckweed on it.'),
  ('tabak', 'V', 'a bundle of dried autumn herb leaves tied with string.'),
 ], copy={'korenarka': 'krakonosov/babka.png', 'dopis_hajna': OBALKA, 'dopis_korenarka': OBALKA},
 mapa=[('svetlo1.png', 'cil', s, '') for s in ('svetlo2', 'svetlo3', 'svetlo4')]
      + [('hrnek_dusicka.png', 'cil', h, '') for h in ('hrnek_hajna', 'hrnek_korenarka', 'hrnek_hastrman')],
 notes=['Bylinkářka je stejná jako v Krakonošově, obrázek je zkopírovaný. Jméno Kořenářka má jen babka z Lhotky, které patří Vrbův dopis.', 'Čtyři světýlka a čtyři hrnky mají vždy jeden společný obrázek.', 'Světnice na samotě je ve hře zvláštní vrstva, ve scéně ji nekresli. Má vlastní obrázek `samota.png`, je to druhá scéna stejného formátu.']),

O('martinov', [
  ('pozadi', 'S', """Scene: Martinov on a grey November day before the first snow, seen from slightly above like a stage set. Bare trees, a grey sky, a muddy road.
Layout: across the top (about 25 %) an old town gate with a tower in the centre, a beggar\'s corner by the wall on the left and a church on the right; in the middle row (about 52 %) a poor cottage on the left and a little house of two orphans in the centre and on the right; at the bottom (about 77 %) an inn on the left and a bakery on the right."""),
  ('vojak', 'F', 'a Roman soldier on a white horse in a red cloak, a sword at his side, a kind face (St Martin from the legend).'),
  ('zebrak', 'P', 'a poor shivering beggar in rags, kneeling and hugging himself against the cold.'),
  ('farar', 'P', 'the parish priest, a plump man in a black cassock, licking his lips at the thought of roast goose.'),
  ('babka', 'P', 'old Mrs Kmochová, a thin old woman in a thick shawl, shivering in a cold room.'),
  ('honzik', 'P', 'Honzík, a thin orphan boy with a patched cap, hungry eyes.'),
  ('anicka', 'P', 'Anička, a little orphan girl in a too-big coat, holding her brother\'s hand out of the picture.'),
  ('hospodsky', 'P', 'the innkeeper, a tall lanky bald man with grey bushy sideburns and no moustache, a cheerful red nose, a long green innkeeper\'s apron over a striped waistcoat, holding a jug of young St Martin\'s wine.'),
  ('pekar', 'P', 'the village baker, a man, in a white cap holding a big round loaf.'),
  ('plast', 'V', 'a warm blue-grey postal greatcoat with brass buttons, folded.'),
  ('plast_a', 'V', 'one half of a blue-grey greatcoat with brass buttons, cut cleanly down the middle.'),
  ('pecen_a', 'V', 'half of a round loaf of bread, showing the soft inside.'),
  ('husa', 'V', 'a roast goose wrapped in white linen, golden and steaming.'),
 ], copy={'pecen': CHLEBA, 'dopis_hospodsky': OBALKA},
 mapa=[('plast_a.png', 'karta', 'plast_b', ''), ('pecen_a.png', 'karta', 'pecen_b', '')],
 notes=['Hospodský je vysoký, hubený a plešatý, bez kníru, se zelenou zástěrou. Nesmí vypadat jako pekař.']),

O('faust', [
  ('pozadi', 'S', """Scene: the Faust house in Prague shown in cross-section like a doll\'s house, four floors high, on a gloomy November day. Left of centre a ragged hole goes through all the ceilings from the roof to the cellar, with a rope and a basket hanging in it. On the right, the rooms and windows of the tenants on every floor.
Layout: the attic at about 20 %, the first floor at about 38 %, the second floor at about 56 %, the ground floor with the entrance at about 78 %."""),
  ('kominik', 'P', 'a chimney sweep in the attic, sooty, a black top hat, holding a rope.'),
  ('vdova', 'P', 'widow Kukaňová, a small old lady in black lace with a cup of tea, curious.'),
  ('student', 'P', 'Mladecký, a sleepy student with messy hair and a nightcap, yawning, a book under his cheek.'),
  ('student_vzhuru', 'P', 'Mladecký, the same student, now wide awake: his face and nightcap sprinkled with black soot, sneezing, an open thick red book in his hands.'),
  ('kos', 'M', 'a wicker basket hanging on a rope.'),
  ('domovnice', 'P', 'the concierge, a stern woman with grey curls, a broom and a ring of keys.'),
  ('zednik', 'P', 'a bricklayer with a trowel and a paper cap, dusty with mortar, puzzled.'),
  ('dopis_vdova', 'V', 'a very fat envelope stuffed with many pages, tied with string.'),
  ('stetky', 'V', 'chimney sweep brushes and an iron ball on a rope.'),
  ('ucebnice', 'V', 'a thick dusty red clothbound book with a ribbon bookmark, no title.'),
  ('tolar', 'V', 'one big old silver thaler coin with an embossed lion, shiny, no letters or numbers.'),
 ], copy={'dopis_domovnice': OBALKA},
 mapa=[('student_vzhuru.png', 'cil', 'student', '🧑‍🎓')]),

O('hodinov', [
  ('pozadi', 'S', """Scene: Hodinov at night in late autumn, seen from slightly above like a stage set, deep blue night colours with warm lamp light. A round moon above a castle ruin on a hill at the top.
Layout: at about 27 % on the left an inn with lit windows; at about 27 % in the centre the village green with a stone column; at about 42 % on the right a big old linden tree with a bench; at about 50 % in the centre an open space by a wall; at about 62 % on the left a bakery; at about 73 % on the right a bench under a lantern."""),
  ('hospodsky', 'P', 'the innkeeper, a man, closing up for the night, a candle in one hand and a big key in the other.'),
  ('ponocny', 'P', 'the old village night watchman (ponocný) around 1930, a long grey moustache and kind eyes, a plain wide black felt hat without feathers, a long dark woollen coat. He holds a plain old iron halberd (a simple axe blade with a spike and a small back hook, no ornaments or holes) on a long wooden shaft and a lit lantern. A curved natural cow horn (creamy brown with a darker tip, a small mouthpiece at the narrow end) hangs on a leather strap across his chest.'),
  ('marka', 'P', 'Mařka, a young woman with a shawl, waiting under a linden tree at night, hopeful.'),
  ('pekar', 'P', 'the baker at two in the morning, sleepy, in a white cap, rubbing his eyes.'),
  ('lavicka', 'M', 'a wooden bench under a street lantern at night.'),
  ('koralka', 'V', 'a small flat glass flask of plum brandy with a cork.'),
  ('pani', 'P', 'the White Lady, a shy translucent ghost of a young noblewoman in a flowing white gown and veil, hiding half her face behind her hand.'),
  ('hospoda_tma', 'E', 'the inn on the upper left is closed for the night: all its windows are dark, the lamp by its door is out and the door is shut. Only moonlight on its walls. Everything else stays as it is.'),
  ('pekarna_tma', 'E', 'the bakery at the bottom left is asleep: its shop window is dark, no light inside, the bread in the window only faintly visible in the moonlight. Everything else stays as it is.'),
 ], copy={'prsten': PRSTEN, 'dopis_hospodsky': OBALKA, 'dopis_marka': RUZOVA, 'dopis_pani': LISTINA, 'dopis_pekar': OBALKA, 'vrbuv_dopis': VRBA},
 vyrez=[('hospoda_tma.png', '0', '12', '37', '54'), ('pekarna_tma.png', '0', '50', '32', '100')],
 notes=['Bílá paní se zkopíruje i na hrad Strachov.', 'Hospoda po desáté zhasne a pekárna se rozsvítí až ve dvě, proto dvě upravené scény (hospoda_tma, pekarna_tma).']),

O('snezna', [
  ('pozadi', 'S', """Scene: the valley village of Sněžná on the last day of November, heavy snow clouds over the mountains, seen from slightly above like a stage set.
Layout: at about 25 % in the centre a small post office with a counter window; in front of it at about 50 % a long wooden counter in the open; at about 77 % on the left the start of a steep snowy mountain trail with a wooden marker pole; a bus stop in the middle; at about 75 % on the right the lower station of a small cable car going up into the clouds."""),
  ('hreben', 'S', """Scene: the snowy mountain ridge above Sněžná on the last day of November, heavy grey snow clouds, seen from slightly above like a stage set.
Layout: at about 30 % on the left a small wooden mountain cottage half buried in snow; at about 18 % on the right a little meteorological station with a weather vane and instrument hut on the summit; at about 56 % in the centre a wooden mountain chalet with a smoking chimney; at about 82 % on the left the end of a trail with a marker pole; at about 80 % on the right the upper station of a small cable car."""),
  ('posta', 'P', 'Sedlák the old postmaster, a grey-haired man with round glasses and a postal cap, behind a counter window.'),
  ('vnuk', 'P', 'Pepík, a boy in a knitted hat and mittens, waiting for his grandma.'),
  ('babka', 'P', 'old Mrs Horáčková, a tough mountain grandmother in a thick wool shawl and a fur hat, rosy cheeks.'),
  ('meteorolog', 'P', 'a meteorologist in a fur coat and goggles, holding a little wind gauge.'),
  ('chatar', 'P', 'the mountain hut keeper, a bearded cook with a ladle and a knitted sweater.'),
  ('stezka', 'M', 'a snowy mountain trail with a tall wooden marker pole.'),
  ('lanovka', 'M', 'a small red cable-car cabin hanging on a steel wire over snowy trees.'),
  ('baterie', 'V', 'a small sturdy wooden crate with rope handles, packed tightly with six big old-fashioned dry-cell batteries for a radio transmitter, standing upright side by side: each one a tall square block in a plain dark-brown cardboard casing with two brass screw terminals with knurled nuts on its top, straw packing between them. Not modern round AA batteries, no button tops, no shiny metal jackets, no stripes, no lettering.'),
  ('sneznice', 'V', 'a pair of old wooden snowshoes with leather straps.'),
  ('pohledy', 'V', 'a bundle of picture postcards tied with string.'),
  ('perina', 'V', 'a grandmother\'s big old-fashioned feather duvet in a red-and-white checked cotton cover, rolled up into a fat bundle and tied around twice with rough string for carrying, so overstuffed with feathers that it bulges up between the strings like a snowdrift, one small white feather peeking out of a seam. A real heavy bed cover with soft natural folds, not a pillow, not a cushion, not quilted in squares.'),
  ('mourek', 'V', 'a grey tabby cat curled up asleep in a ball.'),
 ], copy={'dopis': OBALKA, 'noviny': NOVINY},
 mapa=[('dopis.png', 'cil', 't_dopis', ''), ('baterie.png', 'cil', 't_baterie', ''), ('noviny.png', 'cil', 't_noviny', ''),
       ('sneznice.png', 'cil', 't_sneznice', ''), ('babka.png', 'karta', 'babicka', '')],
 notes=['Zásilky na pultu mají stejné obrázky jako v brašně. Babička jako „věc v brašně“ má svůj portrét.', 'Hřeben nahoře je ve hře zvláštní vrstva, ve scéně je jen údolí. Hřeben má vlastní obrázek `hreben.png`, je to druhá scéna stejného formátu.']),
]
