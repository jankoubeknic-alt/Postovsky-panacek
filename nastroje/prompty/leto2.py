from spolecne import *

POLE_ZMENY = {'p00': '😈🟫', 'p01': '🌾😈🟫', 'p02': '🌾😈🟫', 'p10': '🌾😈🟫', 'p11': '🌾🟫', 'p12': '🌾😈🟫',
              'p13': '🌾😈🟫', 'p20': '🌾😈🟫', 'p21': '🌾😈🟫', 'p23': '🌾😈'}
POLE_OBRAZEK = {'🌾': 'pole.png', '😈': 'pole_cert.png', '🟫': 'pole_zorane.png'}

OBCE = [
O('tukov', [
  ('pozadi', 'S', """Scene: Ťukov on a June morning, seen from slightly above like a stage set. Telegraph wires run over the whole village.
Layout: at about 22 % in the centre a telegraph office with a pole and wires; at about 37 % on the left a church decorated for a wedding; at about 37 % on the right a gamekeeper\'s lodge; in the middle a small chateau and a tannery by a brook; at about 77 % on the left a village school; at about 77 % on the right the edge of a forest."""),
  ('nevesta', 'P', 'a bride in a white dress and a veil, waiting impatiently for her roses.'),
  ('myslivec', 'P', 'a hunter in a green coat with a feathered hat, proud, a pipe in his mouth.'),
  ('kuchar', 'P', 'the chateau chef in a tall white hat, a wooden spoon in hand, expecting chickens.'),
  ('kozeluh', 'P', 'the tanner in a leather apron, his hands stained brown.'),
  ('sbormistr', 'P', 'the choirmaster with a baton and a tuning fork, longing for a singing bird.'),
  ('houbarka', 'P', 'the mushroom picker, a plump middle-aged countrywoman in a red flowered headscarf, holding three big brown porcini mushrooms awkwardly in her bare hands and in the lifted corner of her apron, one about to slip, looking a little helpless because she has nothing to carry them in. No basket anywhere, no bag, no bowl.'),
 ], copy={'telegrafistka': 'hluchov/telegrafistka.png', 'roze_a': BALIK, 'roze_b': BALIK, 'kure_a': BALIK, 'kure_b': BALIK, 'kos_a': BALIK, 'kos_b': BALIK},
 notes=['Telegrafistka Ťuková je stejná jako v Hluchově, obrázek je zkopírovaný.', 'Šest balíků má společný obrázek, liší se jen popisem ve hře.', 'Houbařka na začátku koš nemá, objednala si ho. Proto drží hřiby v rukou a v zástěře.']),

O('kocici', [
  ('pozadi', 'S', """Scene: Kočičí Lhota on a June day, a little village by a forest, seen from slightly above like a stage set.
Layout: at about 25 % on the left a vegetable garden with cucumbers; at about 25 % on the right a pasture with a wooden fence; at about 45 % on the left a small cottage by the forest; at about 58 % slightly right of centre a wooden table in the garden (a cake will be built on it); at about 46 % on the right a tall wooden fence; at the bottom (about 77 %) a butcher\'s shop on the left, a bakery in the centre and a little mouse hole in a stone wall on the right."""),
  ('zahradnik', 'P', 'Mr Okurka the gardener, a skinny man in a straw hat holding a big cucumber.'),
  ('krava', 'F', 'Stračena, a friendly spotted cow with a bell, chewing grass.'),
  ('pejsek', 'F', 'a small friendly brown-and-white dog standing on its hind legs, wearing a little apron, flour on its nose.'),
  ('kocicka', 'F', 'a small grey-and-white cat standing on its hind legs, wearing a headscarf and an apron, holding a wooden spoon.'),
  ('zlypes', 'F', 'a big shaggy grey bad dog peeking over a fence, licking its lips.'),
  ('dort', 'M', 'a big mixing bowl with a wooden spoon on a garden table.'),
  ('reznik', 'P', 'Buřtík the butcher, a round jolly man with a string of sausages.'),
  ('pekarka', 'P', 'Mrs Housková the baker with a basket of bread rolls.'),
  ('myska', 'F', 'a tiny grey mouse peeking out of a hole in a stone wall, holding a piece of cheese.'),
  ('mouka', 'V', 'a paper bag of flour with a dog paw print and a cat paw print on it.'),
  ('slehacka', 'V', 'a clay mug of fluffy whipped cream.'),
  ('rohlik', 'V', 'a Czech rohlík: one long thin slightly curved white bread roll with diagonal twisted ridges along its whole length, a day old, dry and cracked. Not a round bun, not a croissant.'),
  ('pozvanka', 'V', 'a small handmade invitation card on cream paper with a drawn cake on it, signed with a dog paw print and a cat paw print, no letters.'),
  ('okurka', 'V', 'a green crunchy cucumber.'),
 ], copy={'dopis_krava': OBALKA, 'burt': BURT, 'syr': SYR},
 notes=['Pozvánku psali pejsek s kočičkou tlapkou a packou, proto má vlastní obrázek. Rohlík je český, dlouhý a stočený, ne kulatá houska.']),

O('lazne', [
  ('pozadi', 'S', """Scene: the spa town of Lázně Bílá on a June afternoon, seen from slightly above like a stage set.
Layout: at about 30 % in the centre an elegant spa hotel with a doctor\'s window full of violets; at about 55 % on the left a white colonnade with a post box; at about 50 % on the right a round music pavilion; at about 68 % in the centre a little pavilion over a mineral spring; at the bottom (about 80 %) a park with flower beds and benches."""),
  ('lekarka', 'P', 'Dr Vlková the spa doctor, a woman in a white coat with a stethoscope and a violet in her buttonhole.'),
  ('radova', 'P', 'Mrs Radová, an elegant lady in a huge flowered hat, curious, a fan in her hand.'),
  ('kapelnik', 'P', 'Pivoňka the bandmaster with a violin and a curled moustache.'),
  ('pramen', 'M', 'a little spa spring pavilion with a stone fountain and a cup on a chain.'),
  ('plukovnik', 'P', 'Colonel Hrubý, a retired old officer staying at the spa as a guest, in civilian clothes: a light cream linen summer suit, a straw boater hat, a monocle, a big white moustache, a walking stick, a stiff military posture and a grumpy face. No uniform, no peaked cap.'),
  ('pokojska', 'P', 'Anička, a young woman, the chambermaid in a white cap and apron, holding a broom, dreamy.'),
  ('anonym', 'V', 'an envelope with green scratchy ink scribbles, no readable letters.'),
  ('medaile', 'V', 'a small parcel with a red ministry seal and a medal ribbon peeking out.'),
  ('noty', 'V', 'a few sheets of sheet music tied with a ribbon, with notes but no letters.'),
  ('pohled', 'V', 'a picture postcard lying slightly tilted, one corner slightly bent, a white border, showing a painted view of New York around 1930 with tall skyscrapers and the Statue of Liberty in the harbour. No letters, no writing.'),
 ],
 notes=['Plukovník je na lázních jako host, v civilu. Nesmí vypadat jako kapelník v uniformě.']),

O('novaves', [
  ('pozadi', 'S', """Scene: Nová Ves u Staré Vsi on a June day, seen from slightly above like a stage set. A straight white line is painted across the village green from the top to the bottom, splitting it into two halves.
Layout: at about 22 % on the white line a big old pear tree; at about 53 % on the line a small customs hut with a striped barrier; on the left half an office and a cottage with blue roofs; on the right half an office and a cottage with red roofs."""),
  ('hruska', 'M', 'a big old pear tree full of pears, standing exactly on a white painted line.'),
  ('novy', 'P', 'the mayor of Nová Ves, a younger man with a neat moustache and a blue tie, stubborn.'),
  ('stary', 'P', 'the mayor of Stará Ves, an old man with grey sideburns and a red waistcoat, stubborn.'),
  ('celnik', 'P', 'the customs officer in a uniform and a peaked cap, standing at a striped barrier, very serious.'),
  ('maruska', 'P', 'Maruška, a young woman with a blue ribbon in her hair, in love.'),
  ('tonda', 'P', 'Tonda, a young man with a red scarf, in love.'),
  ('pozvanka_n', 'V', 'a wedding announcement card with two hearts under a pear tree drawn on it, no letters.'),
  ('barva', 'V', 'a tin bucket of green paint with a brush.'),
 ], copy={'katastr': LISTINA}, mapa=[('pozvanka_n.png', 'karta', 'pozvanka_s', '')]),

O('konikov', [
  ('pozadi', 'S', """Scene: Koníkov on a June day, seen from slightly above like a stage set. A road runs in a big loop around the picture.
Layout: at about 23 % on the left a post office; at about 23 % on the right an inn; at about 75 % on the right a watermill; at about 75 % on the left a small chateau with a garden; inside the loop a green meadow; along the road near the top a bench by the post office and a student\'s spot near the inn."""),
  ('koci', 'M', 'the empty coachman\'s box of a yellow postal stagecoach with reins and a brass post horn on the seat.'),
  ('prednosta', 'P', 'the post office master in a dark uniform with a cap, holding a timetable.'),
  ('babka', 'P', 'an old country woman with a goose under her arm, waiting for a ride.'),
  ('hostinsky', 'P', 'the innkeeper with a beer mug, waiting for his newspaper.'),
  ('student', 'P', 'a young man, a student with a cap and a small suitcase, eager to travel.'),
  ('mlynar', 'P', 'the miller covered in flour, holding a broken sieve.'),
  ('hrabenka', 'P', 'the countess with a lace parasol and pearls, very grand.'),
  ('mouka', 'V', 'a sack of fine white flour tied with string.'),
  ('dopis_hrabenka', 'V', 'an elegant cream-coloured envelope from Vienna, closed with a red wax seal bearing a small coat of arms, a postage stamp in the corner, no letters.'),
 ], copy={'balik_mlynar': BALIK, 'noviny_hostinsky': NOVINY, 'odpoved': OBALKA},
 notes=['Dopis z Vídně pro hraběnku je úřední s pečetí, ne růžový se srdíčkem.']),

O('ozvenov', [
  ('pozadi', 'S', """Scene: Ozvěnov, a deep valley with steep rocky slopes in July, seen from slightly above like a stage set.
Layout: at the top a quarry with a tall rock wall; at about 43 % on the left slope an old cottage; at about 43 % on the right slope another old cottage, facing it; at about 58 % in the centre an inn at the bottom of the valley; at about 77 % on the left a brook with a narrow wooden footbridge."""),
  ('ozvena', 'F', 'Mrs Echo, a gentle translucent lady made of grey stone and air, hair like a breeze, a hand cupped at her mouth, half disappearing into a rock wall.'),
  ('hromada', 'P', 'Uncle Hromada, an old stubborn man with a bushy grey beard and a hat, arms crossed, looking to the left.'),
  ('hromadka', 'P', 'Uncle Hromádka, an old stubborn man with a white moustache and a cap, arms crossed, looking to the right.'),
  ('hostinsky', 'P', 'the innkeeper, a stout middle-aged man, bald and clean-shaven, with round glasses and a white apron, reading a newspaper aloud.'),
  ('deti', 'F', 'three children on a wooden footbridge shouting into the valley.'),
  ('krmeni', 'V', 'a small sack of chicken feed with grains spilling out.'),
  ('pohled', 'V', 'a picture postcard lying slightly tilted, one corner slightly bent, a white border, showing a painted view of a Canadian lake with dark pine forest and a bright red maple tree in autumn colours. No letters, no writing.'),
  ('prani', 'V', 'a picture postcard lying slightly tilted, one corner slightly bent, a white border, showing a painted view of a deep rocky valley with an old cottage on each slope, facing each other, and a little inn at the bottom. No letters, no writing.'),
 ], copy={'noviny': NOVINY, 'slepice': SLEPICE, 'vrbuv_dopis': VRBA}),

O('prokopov', [
  ('pozadi', 'S', """Scene: Prokopov in July, seen from slightly above. At the very top a monastery above the river Sázava. The whole lower two thirds of the picture is one big field divided into a neat grid of small plots, four columns and three rows, with paths between them. A wooden plough lies by the field on the left."""),
  ('prokop', 'P', 'St Procopius, an old abbot with a long white beard, a black Benedictine habit with a hood and a wooden abbot\'s crosier, calm and strong.'),
  ('dopis_prokop', 'V', 'a folded parchment letter sealed with a red wax seal showing a cross.'),
  ('cert', 'F', 'a hairy black devil harnessed to a wooden plough, sulking.'),
  ('sedlak', 'P', 'a farmer with a hoe, sweaty and worried about his field.'),
  ('pole', 'M', 'a small square plot of ripe wheat seen from above.'),
  ('pole_zorane', 'M', 'a small square plot of freshly ploughed brown earth with straight furrows, seen from above.'),
  ('pole_cert', 'M', 'a small square plot of wheat with a black devil pulling a plough across it, seen from above.'),
  ('kamen03', 'M', 'a big grey boulder in a field.'),
 ], copy={'dopis_sedlak': OBALKA},
 skip=['nahoru', 'dolu', 'doleva', 'doprava'],
 mapa=[('kamen03.png', 'cil', 'kamen22', '')]
      + [('pole_cert.png' if p == 'p00' else 'pole.png', 'cil', p, '') for p in POLE_ZMENY]
      + [(POLE_OBRAZEK[z], 'cil', p, z) for p, zmeny in POLE_ZMENY.items() for z in zmeny],
 notes=['Políčka mají tři společné obrázky: obilí, zorané pole a čert s pluhem.', 'Šipky na řízení pluhu zůstanou jako emoji, jsou tak nejčitelnější.']),

O('neumetely', [
  ('pozadi', 'S', """Scene: Neumětely in early medieval Bohemia on a July day, seen from slightly above like a stage set.
Layout: at about 27 % on the left a wooden farmstead of a nobleman; at about 33 % in the centre a stable; at about 27 % on the right a castle gate with a wooden drawbridge; at about 60 % across the middle a high stone castle wall; at the bottom (about 75 %) a wheat field on the left and a small mine with a windlass on the right."""),
  ('nadvori', 'S', """Scene: the courtyard of the prince's castle in early medieval Bohemia, seen from inside on a July day, like a stage set. Stone walls, wooden buildings, cobbles and straw.
Layout: at about 24 % on the left the prince's wooden palace with a carved balcony; at about 24 % on the right a stone prison tower with a barred door; at about 62 % on the left an executioner's wooden block on a small platform; at about 64 % on the right the big wooden castle gate seen from inside, closed with a beam; the bottom part is an open cobbled courtyard."""),
  ('horymirova', 'P', 'Horymír\'s wife, a noblewoman of old Bohemia with a white veil and a simple embroidered dress, worried.'),
  ('semik', 'F', 'Šemík, a beautiful snow-white horse with a white mane, standing in a stable, clever eyes.'),
  ('vratny', 'P', 'the castle gatekeeper in a mail shirt and a round helmet with a spear, strict.'),
  ('hradba', 'M', 'a very high stone castle wall with battlements.'),
  ('sedlaci', 'F', 'three farmers in linen shirts holding a petition and their caps.'),
  ('havir', 'P', 'a rough medieval miner with a pickaxe and a leather hood, defiant.'),
  ('knize', 'P', 'the duke on a wooden throne with a simple golden circlet and a fur-trimmed cloak, stern.'),
  ('horymir', 'P', 'Horymír, a proud nobleman of old Bohemia with long brown hair, a long brown beard and a green cloak, in chains, calm and brave.'),
  ('kat', 'P', 'the executioner in a red hood with a big axe, surprised.'),
  ('brana', 'M', 'a heavy wooden castle gate seen from the inside, with an iron bar.'),
  ('horymir_doma', 'F', 'Horymír, the proud nobleman with long brown hair, a long brown beard and a green cloak, riding the snow-white horse Šemík, free and triumphant.'),
  ('dopis_horymir', 'V', 'a small rolled parchment letter tied with a thin leather string and sealed with a blob of red wax, early medieval.'),
  ('oves', 'V', 'a small sack of oats.'),
  ('propustka', 'V', 'a small parchment pass with a big ducal wax seal.'),
  ('prosba', 'V', 'a rough sheet of early medieval parchment, a few lines of tiny grey scribbles at the top (no readable text) and below them many small hand-drawn crosses in uneven rows as signatures of farmers who cannot write, no seal, no coat of arms.'),
 ],
 mapa=[('semik.png', 'karta', 'semik', ''), ('dopis_horymir.png', 'karta', 'dopis_domu', '')],
 notes=['Nádvoří hradu zevnitř je ve hře zvláštní vrstva, ve scéně ho nekresli. Má vlastní obrázek `nadvori.png`, je to druhá scéna stejného formátu.']),

O('dlouha', [
  ('pozadi', 'S', """Scene: Dlouhá Široká on a July day, a village where everything is too high, too far or too hidden, seen from slightly above like a stage set.
Layout: at about 20 % on the right a very tall narrow bell tower; at about 25 % on the left a dark forest; at about 28 % in the centre a steep hill; at about 48 % on the left a deep stone well; at about 52 % left of centre a bride\'s cottage; at about 46 % on the right a watermill with a dry millrace; at about 70 % right of centre a pond with a tiny island; at about 75 % on the left a road blocked by a huge boulder."""),
  ('vez', 'P', 'the bell-ringer leaning out of a high tower window, a rope in his hand, locked in.'),
  ('les', 'M', 'a dark thick forest.'),
  ('kopec', 'M', 'a steep green hill with a winding path.'),
  ('studna', 'M', 'a very deep old stone well.'),
  ('nevesta', 'P', 'Liduška the bride in a wreath and a folk dress, sad because her ring fell into the well.'),
  ('mlyn', 'P', 'the miller in a floury cap, looking at his dry millrace.'),
  ('rybnik', 'M', 'a pond with a tiny island in the middle.'),
  ('poustevnik', 'P', 'a hermit with a long grey beard and a brown habit, reading on a tiny island.'),
  ('kamen', 'M', 'a huge boulder lying across a road.'),
  ('dlouhy', 'F', 'Long, a very tall thin man in a hat who can stretch himself as high as a tower, smiling.'),
  ('siroky', 'F', 'Broad, a very round wide man who can swell up like a barrel and drink a whole pond, cheerful.'),
  ('bystrozraky', 'F', 'Sharp-Eyes, a slim man with a blindfold over his eyes, his eyes so sharp that they crack stones.'),
  ('prsten', 'V', 'a small gold ring with a little blue stone.'),
  ('ostruvek_suchy', 'E', 'the pond is drunk dry. Where the water was, show a muddy brown pond bottom with a few small shallow puddles and stranded water lilies. The little island with its tree now stands on the dry muddy bottom. The reeds, the fence and the banks stay as they are.'),
  ('balvan_rozbity', 'E', 'the huge boulder on the dirt road at the bottom left is gone. It is smashed into a small pile of broken stones at the roadside and the road is free. Everything around it stays as it is.'),
 ], copy={'dopis_zvonik': OBALKA, 'balik_poustevnik': BALIK, 'dopis_mlynar': OBALKA},
 vyrez=[('ostruvek_suchy.png', '36', '54', '100', '89'), ('balvan_rozbity.png', '0', '60', '46', '100')],
 notes=['Dlouhý, Široký a Bystrozraký jsou postavy z Erbenovy pohádky. Popis je vlastní, nesmí připomínat žádný film.']),

O('mnoukov', [
  ('pozadi', 'S', """Scene: the Fousek farmyard in Mňoukov in July, seen from slightly above like a stage set.
Layout: at about 28 % on the left a farmhouse; at about 28 % on the right a hayloft; at about 40 % in the centre an open yard; at about 53 % on the left a henhouse; at about 53 % on the right a pigsty; at about 62 % in the centre a dog kennel; at the bottom (about 77 %) a butcher\'s shop on the left and a pear tree on the right."""),
  ('babicka', 'P', 'Grandma Fousková, a kind old woman in a headscarf, looking for her lost cat.'),
  ('senik', 'M', 'a wooden hayloft full of hay.'),
  ('kozel', 'F', 'Mečoun, a clever billy goat with a long beard, chewing a newspaper.'),
  ('prase', 'F', 'Kvído, a pink piglet with a curly tail, sniffing.'),
  ('pes', 'F', 'Hafan, a big shaggy farm dog sitting in front of his kennel, suspicious.'),
  ('reznik', 'P', 'Kotleta the butcher, a big bearded man with a blunt knife, annoyed.'),
  ('strom', 'M', 'a pear tree with ripe pears.'),
  ('strom_kocour', 'M', 'a pear tree with ripe pears and a scared striped tabby cat clinging high up in its branches.'),
  ('kocour', 'V', 'a striped tabby tomcat peeking out of a leather bag, clever eyes.'),
  ('psani', 'V', 'half a newspaper page with clumsy scribbles, a paw print and a hoof print, no readable letters.'),
 ], copy={'slepice': SLEPICE, 'noviny': NOVINY, 'dopis_babicka': OBALKA, 'balicek': BALIK, 'kost': KOST},
 mapa=[('strom_kocour.png', 'cil', 'strom', '🙀')]),

O('kocourkov', [
  ('pozadi', 'S', """Scene: Kocourkov, the village of fools, on an August day, seen from slightly above like a stage set.
Layout: at about 23 % in the centre a town hall without any windows, sacks lying in front of it; at about 37 % on the left a pretty cottage with flowers; at about 37 % on the right a cottage with a messy doorstep; at about 47 % in the centre an inn; at about 60 % on the left a tree stump in a clearing; at about 60 % on the right a field of rye; at the bottom (about 78 %) a farmstead on the left and a basket stall on the right."""),
  ('starosta', 'P', 'Mudrlant, the mayor of Kocourkov, a self-important man in a chain of office, carrying a sack he believes is full of sunlight.'),
  ('bozka', 'P', 'Božka, a young woman with a plait, sweet and patient.'),
  ('drbna', 'P', 'Pavlína, an old village gossip with a sharp pointed nose and narrowed curious eyes, a dark brown headscarf, whispering behind her raised hand. Her hands hold nothing, no broom.'),
  ('hospodsky', 'P', 'Kalný the innkeeper, a shifty man pouring wine from a jug.'),
  ('myslivec', 'P', 'Střelený the hunter, a man in a green hat looking for his rifle, embarrassed.'),
  ('pole', 'M', 'a field of rye with a hunting rifle lying in it.'),
  ('sedlak', 'P', 'Matouš the farmer, a simple man scratching his head.'),
  ('kosikarka', 'P', 'the basket seller, a cheerful woman surrounded by wicker baskets.'),
  ('kos', 'V', 'a sturdy wicker basket with a handle.'),
  ('koste', 'V', 'a Czech besom broom: a thick bundle of thin dry bare birch twigs, brown and grey, without any leaves, tied with willow bands to a long straight wooden handle.'),
  ('smeti', 'E', 'a big heap of household rubbish lies in front of the door of the cottage on the right (in the upper right part of the picture), piled up to the door handle: broken pots, rags, cabbage leaves, potato peelings, an old shoe and straw. There is no broom anywhere near that cottage. Everything else stays as it is.'),
  ('zajic', 'V', 'a live brown hare sitting in an open wooden crate.'),
  ('vino', 'V', 'a glass bottle of clear white wine with a cork.'),
  ('flinta', 'V', 'an old hunting rifle with ears of rye stuck to it.'),
 ], copy={'ucet': 'holubnik/dopis_baca.png'},
 vyrez=[('smeti.png', '70', '8', '100', '38')],
 notes=['Pavlína koště dostane poštou, proto ho na portrétu nedrží. Koště je z holých suchých březových proutků, bez listí. Hromada smetí u jejího prahu zmizí, až začne zametat.']),
]
