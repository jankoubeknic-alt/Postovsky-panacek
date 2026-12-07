from spolecne import *

OBCE = [
O('razitkov', [
  ('pozadi', 'S', """Scene: Razítkov, the most bureaucratic village in the district, on an early March day, seen from slightly above like a stage set.
Layout: at the top a stern office building with two little service windows side by side (at about 28 %, one left of centre and one right of centre); in front of it at about 58 % a park bench with a blank sign on a post; at about 50 % on the left a tidy cottage; at about 48 % on the right a mayor\'s house with a flag; at the bottom (about 75 %) an old woman\'s cottage on the left and a dog kennel with a blank sign on the right."""),
  ('okenko1', 'P', 'a strict office clerk woman with a bun, half-moon glasses and two rubber stamps, behind a service window.'),
  ('okenko2', 'P', 'a sleepy office clerk man with sleeve protectors and a pen behind his ear, behind a service window.'),
  ('maminka', 'P', 'Mother Razítková, a plump old woman with a lunch tin wrapped in a cloth, worried about her son.'),
  ('starosta', 'P', 'Mayor Pečeť, a stiff man in a frock coat with a giant rubber stamp hanging on a chain around his neck.'),
  ('lavicka', 'M', 'a green park bench next to a sign on a post with an official stamp drawn on it, no letters.'),
  ('babka', 'P', 'old Mrs Kalinová, a cheerful tiny old lady with a walking stick and an ink blot on her finger.'),
  ('pes', 'F', 'Azor, a big fluffy friendly dog with a confused expression, sitting by a kennel.'),
  ('znamka', 'V', 'a round tin dog tag on a small ring.'),
  ('rizky', 'V', 'a metal lunch tin with three breaded schnitzels.'),
  ('povoleni', 'V', 'a small official permit card stamped twice with round stamps, no readable text.'),
  ('okenko_prazdne', 'M', 'an empty office service window with a little closed curtain and a small bell on the counter, nobody behind it.'),
 ], copy={'duchod': OBALKA, 'ministerstvo': LISTINA, 'zadost': 'krakonosov/stiznost.png', 'potvrzeni': LISTINA},
 mapa=[('okenko2.png', 'cil', 'okenko1', '👨‍💼'), ('okenko_prazdne.png', 'cil', 'okenko2', '🪟')]),

O('holubnik', [
  ('pozadi', 'S', """Scene: Holubník in a valley in March after a flood, seen from slightly above like a stage set. A swollen river with two broken bridges runs across the village.
Layout: at the very top on the left a gamekeeper\'s lodge on a hill, on the right a shepherd\'s hut under a mountain ridge, and a hot-air balloon hanging over the village; at about 25 % in the centre a tall wooden pigeon loft; at about 33 % on the left a church roof; at about 37 % on the right an inn; at about 46 % left of centre a garden wall; at about 60 % on the right a butcher\'s shop; at about 62 % on the left a farmyard; at the bottom (about 75 %) a small dairy."""),
  ('holubar', 'P', 'Mr Hrdlička the pigeon keeper, an old man with a flat cap and a grey pigeon on his shoulder, gentle.'),
  ('kostel', 'M', 'a church roof with a little tower, pigeons\' perch.'),
  ('kocour', 'F', 'Mourek, a big grey tabby tomcat sitting on a wall, licking his lips.'),
  ('hostinsky', 'P', 'the innkeeper, a man, with a pot of goulash and a ladle, worried about cheese.'),
  ('reznik', 'P', 'the butcher, a broad bearded man in a striped apron with a knife and a ring of sausages.'),
  ('babka', 'P', 'an old farmer woman holding a fat brooding hen.'),
  ('mlekarka', 'P', 'the dairy woman with a milk can and rosy cheeks.'),
  ('koreni', 'V', 'three small paper bags of spices (marjoram, pepper, caraway) tied together.'),
  ('mleko', 'V', 'a clay mug of warm milk.'),
  ('kvocna', 'V', 'a fat speckled brooding hen sitting comfortably.'),
  ('holub_hajovna', 'V', 'a grey pigeon with a few pine needles in its feathers.'),
  ('holub_salas', 'V', 'a white pigeon, fluffy and round.'),
  ('holub_balon', 'V', 'a pretty light brown dove with a small ribbon on its leg.'),
  ('dopis_baca', 'V', 'a small paper delivery slip with a round shop stamp and scribbles, no readable text.'),
  ('klobasy', 'V', 'a ring of fresh smoked Czech sausages tied together with a string, straight from the village butcher, a sprig of marjoram beside it.'),
 ], copy={'dopis_hajny': OBALKA, 'dopis_balonar': TELEGRAM, 'vrbuv_dopis': VRBA},
 notes=['Klobásy nejsou kopie buřtu ze Skákalova: řezník dává věnec čerstvých klobás. Do té doby karta ukazuje buřt ze Skákalova.']),

O('stolov', [
  ('pozadi', 'S', """Scene: the surface of the Štolov mine in March, seen from slightly above like a stage set. A tall wooden headframe with a big wheel on the right, a brick engine house on the left, a heap of grey spoil and a little track with a mine cart.
Layout: at about 17 % on the right the top of the headframe with a bell; at about 33 % on the right the cage at the shaft entrance; at about 42 % on the left the engine house door; at about 66 % in the centre a miners\' washhouse and bench."""),
  ('dul', 'S', """Scene: deep underground in the Štolov mine, seen from the front like a cut-away stage set. Brown rock walls, a tunnel held up by wooden timber frames, warm light of oil lamps.
Layout: on the right a vertical shaft with a wooden lift cage reaching up to the top edge, a signal bell on a post at the top right (about 10 %); a long horizontal tunnel across the middle (about 40 to 60 %) with timber supports, rails and a small mine cart; a side niche with a bench on the left at about 42 %; at the bottom (about 72 %) a lower gallery with a hanging miner's lamp on the right."""),
  ('zvonec', 'M', 'a brass mine signal bell on a wooden post with a pull rope.'),
  ('jet', 'M', 'a mine cage, an iron lift basket hanging in a shaft.'),
  ('strojnik', 'P', 'the winding engine operator, a middle-aged man with a cap and a big moustache, his hand on a brass lever, listening for the bell.'),
  ('havirka', 'P', 'a miner\'s wife with a headscarf and a basket of food, waiting at the shaft.'),
  ('rubac', 'P', 'Franta the hewer, a strong miner with a pickaxe and a helmet lamp, sweaty.'),
  ('vozac', 'P', 'Jarda the cart pusher, a young skinny miner pushing a little mine cart, hungry.'),
  ('stajger', 'P', 'the old mine foreman (štajger) with a grey moustache, a safety lamp and a cane.'),
  ('kahan', 'M', 'an old miner\'s oil lamp with a small flame.'),
  ('permonik', 'F', 'a tiny mine goblin (permoník), a little old man with a long grey beard, a red pointed hood and a dusty brown miner\'s smock, a tiny pickaxe over his shoulder, two glowing bright green eyes. He lives in the dark: no lantern, no lamp, no candle, no light in his hands.'),
  ('svacina', 'V', 'a small basket with bread spread with lard and an onion, covered with a checked cloth.'),
  ('varovani', 'V', 'a small crumpled scrap of paper with crooked scratches, smudged with ore dust, no readable letters.'),
  ('chleba', 'V', 'a broken-off chunk of a round rustic rye loaf, the torn side showing the soft crumb, a few crumbs next to it. Only a piece, not a whole loaf.'),
  ('dopis_permonik', 'V', 'a tiny envelope smudged with dark ore dust and glittering specks of silver, sealed with a crooked little blob of wax.'),
 ], copy={'dopis_rubac': OBALKA, 'dopis_stajger': OBALKA, 'vrbuv_dopis': VRBA},
 notes=['Důl pod zemí a tma jsou ve hře zvláštní vrstvy, scéna je jen povrch dolu. Důl pod zemí má vlastní obrázek `dul.png`, je to druhá scéna stejného formátu. Tma zůstává jako ztmavení.']),

O('loutkov', [
  ('pozadi', 'S', """Scene: Loutkov nad Nití, a village built like a puppet theatre stage, in March. At the very top a wooden bridge (the puppeteer\'s walkway) with control bars hanging down; below it the village square as a stage with painted backdrops.
Layout: at about 37 % on the left a carpenter\'s house; at about 37 % on the right a little church with a bell tower; at about 55 % slightly right of centre a fire station; at about 60 % on the left a bakery; at about 62 % on the right an old woman\'s window. Painted wooden houses with visible wood grain."""),
  ('loutkar', 'P', 'Master Drátek the puppeteer, an old man with a long grey beard and a waistcoat, fast asleep with his mouth open.'),
  ('hoblik', 'P', 'Hoblík, a carved wooden marionette of a carpenter father with a brown beard, a leather apron and visible wooden joints and strings.'),
  ('spalicek', 'P', 'Špalíček, a carved wooden marionette of a small boy with a round wooden face, a green cap and visible strings, asking a question.'),
  ('kostelnik', 'P', 'Bimbal the sexton, a wooden marionette with a bell in his hands and strings.'),
  ('hasic', 'P', 'Stříkal the fireman, a wooden marionette in a fireman\'s helmet with strings.'),
  ('pekar', 'P', 'Kynutý the baker, a round wooden marionette with a white cap and strings.'),
  ('babka', 'P', 'Pantoflová, an old wooden marionette woman in slippers and a shawl, dozing.'),
  ('kvasek', 'V', 'a glass jar of bubbling sourdough starter with a cloth over the top.'),
  ('budik', 'V', 'a big tin alarm clock with two bells.'),
  ('hadice', 'V', 'a rolled canvas fire hose with a brass nozzle.'),
  ('doporuceny', 'V', 'a registered letter: a cream envelope with a small red-bordered registered-mail label, a red wax seal and a string tied around it, no readable letters.'),
  ('bryle', 'V', 'a pair of brand-new round reading glasses with thin shiny gold rims, both temple arms whole and neatly folded, sparkling clean lenses, lying on a small open dark-blue spectacle case lined with velvet. Nothing broken.'),
 ], copy={'noty': NOTY},
 notes=['Marionety jsou vlastní postavičky. Nesmí připomínat žádné známé divadelní loutky (žádné velké uši ani frak).']),

O('straky', [
  ('pozadi', 'S', """Scene: Straky nad Blýskavou, a small Czech village on a March day, the last patches of snow, bare trees and pussy willows, seen from slightly above like a stage set. All buildings face the viewer and stand upright.
Layout: at the top centre (about 15 %) a small white church seen straight from the front, symmetrical, its single tower in the middle of the front with a round clock face, an onion dome and a cross on top, a stone wall and steps below it. At about 40 % on the left the parish house, a two-storey house with a stone door frame. At about 40 % on the right the village inn with a wooden porch, a table and benches. At about 68 % on the left a small one-storey village school. At about 72 % on the right a short wooden fence. A dirt road winds from the school up to the church steps. Along the bottom edge (about 85 to 100 %) a small sparkling brook with stones runs straight across the whole width, with no bridge and nothing built on it.
No bird nest and no birds anywhere in the picture."""),
  ('vez', 'M', 'the top of a white church tower with a round clock face, an onion dome and a cross, and a big messy magpie nest of sticks sitting on the tower itself, on the ledge right above the clock face, glittering with stolen shiny things. No trees.'),
  ('vez_prazdna', 'M', 'the top of the same white church tower with a round clock face, an onion dome and a cross, clean with no nest, a cheeky black-and-white magpie sitting on the cross looking offended. No trees.'),
  ('kostelnik', 'P', 'the old sexton, holding on to a wall, dizzy just from looking up.'),
  ('hostinska', 'P', 'the innkeeper, a red-haired woman with her arms crossed, suspicious.'),
  ('ucitel', 'P', 'the teacher, squinting without his glasses, a piece of chalk in his hand.'),
  ('straka', 'F', 'a cheeky magpie sitting on a fence with a shiny spoon in its beak.'),
  ('lzicky', 'V', 'six new shiny silver teaspoons tied with a ribbon.'),
  ('poklad', 'V', 'a small heap of shiny things from a magpie nest, with a few twigs among them: two thimbles, a round bicycle bell, exactly three finger rings (a plain gold band, a silver band and a gold ring with a red stone), an old iron key and a small old teaspoon.'),
 ], copy={'brejle': 'loutkov/bryle.png', 'dopis': OBALKA, 'zebrik': ZEBRIK},
 mapa=[('vez_prazdna.png', 'cil', 'vez', '🔔')],
 notes=['Hnízdo je jen v medailonu věže, ve scéně žádné není. Po sundání hnízda ukáže medailon věž bez hnízda se strakou na kříži.']),

O('lharov', [
  ('pozadi', 'S', """Scene: Lhářov, the village of liars, on the first of April, seen from slightly above like a stage set.
Layout: at about 28 % in the centre a municipal office with framed certificates on the wall; at about 37 % on the left a church; at about 37 % on the right an inn with a closed door; at about 55 % on the left a butcher\'s shop; at about 55 % on the right a school; at the bottom (about 75 %) an old woman\'s bench on the left and a gate with a dog kennel on the right. All signs and certificates are blank."""),
  ('starosta', 'P', 'the mayor with a sly grin, crossing his fingers behind his back, a top hat.'),
  ('kostelnik', 'P', 'the sexton, a very thin, tall and bony bald old man, skinny as a beanpole, a long thin neck, hollow cheeks, very narrow bony shoulders, a loose black coat hanging on him, an innocent look, holding a big church key.'),
  ('hospoda', 'M', 'the wooden door of an inn with a blank sign hanging on it.'),
  ('hostinska', 'P', 'the innkeeper, a plump middle-aged woman with curly auburn hair and a frilly white cap, shouting at the top of her voice, mouth wide open, one hand cupped at her mouth, very loud.'),
  ('reznik', 'P', 'the butcher, an enormously fat round man: a big round face with a double chin, round red cheeks, very wide round shoulders and a huge belly showing at the bottom edge, a huge moustache, a white butcher\'s cap, a striped shirt and a clean white apron, his trousers held up only by a piece of string instead of braces, a cleaver in his hand.'),
  ('ucitelka', 'P', 'the teacher, a young woman with a pointer and a mischievous smile.'),
  ('babka', 'P', 'an old woman on a bench, pretending not to care, a twinkle in her eye.'),
  ('pes', 'F', 'Hafík, a tiny fluffy dog barking very fiercely.'),
  ('pohar', 'V', 'a shiny silver trophy cup on a little wooden base, no engraving.'),
  ('cedule', 'V', 'a small tin sign on a string, completely blank.'),
  ('pohled_ticha', 'V', 'a picture postcard lying slightly tilted, one corner slightly bent, a white border, showing a painted view of the Eiffel Tower in Paris above the river Seine. No letters, no writing.'),
  ('dopis_mlada', 'V', 'a small envelope with a child\'s crayon drawing of a little flower on it and wobbly child\'s scribbles, no readable letters.'),
 ], copy={'balik_hubeny': BALIK, 'dopis_lhar': LISTINA},
 notes=['V Lhářově všichni lžou, ale vzhled mluví pravdu. Řezník je tlustý, kostelník hubený jako tyčka a hostinská křičí. Obrázky musí ukazovat pravdu, ne to, co postavy tvrdí.']),

O('pomlazkov', [
  ('pozadi', 'S', """Scene: Pomlázkov at Easter, a spring village with blossoming trees and green grass, seen from slightly above like a stage set.
Layout: at about 27 % on the left a church; at about 27 % in the centre a willow by a brook; at about 27 % on the right a grandfather\'s cottage; in the middle row (about 50 %) a corner of the green on the left, a cottage door with a bench in the centre and another corner on the right; at the bottom (about 73 %) a farmhouse on the left and a grandmother\'s cottage on the right."""),
  ('kostelnik', 'P', 'the sexton looking up at an empty bell tower, puzzled.'),
  ('vrba', 'M', 'a willow by a brook with long pliable green rods.'),
  ('deda', 'P', 'an old grandfather carving a wooden rattle with a pocket knife.'),
  ('kluci', 'F', 'three cheeky village boys in caps and short trousers, empty-handed (no rattles, no whips, nothing in their hands), one of them pointing up at the sky after the bells, the other two grinning: a small blond boy, a tall boy with dark hair and a red neckerchief, and a freckled boy with a green cap.'),
  ('spani', 'M', 'a wooden bed with a big puffy duvet and a nightcap on the pillow.'),
  ('devcata', 'F', 'three girls in Czech folk costumes, laughing, no eggs anywhere: a blonde girl in a blue headscarf, a brown-haired girl with two plaits and a wreath of spring flowers holding one empty wicker basket, and a red-haired freckled girl in a red headscarf.'),
  ('hospodyne', 'P', 'a young farmer\'s wife about 30 with a red headscarf and an apron, holding a bowl of onion skins for dyeing eggs.'),
  ('babicka', 'P', 'a grandmother with a pot of hot water and a cloth, ready to dye eggs.'),
  ('rehtacka', 'V', 'a wooden Easter rattle with a handle.'),
  ('prouti', 'V', 'eight thin green willow rods.'),
  ('pomlazka', 'V', 'a braided Easter whip of willow rods with colourful ribbons.'),
  ('slupky', 'V', 'a small heap of brown onion skins.'),
  ('vajicka', 'V', 'a small basket of white eggs.'),
  ('kraslice_mokre', 'V', 'brown dyed eggs drying on a cloth, still shiny wet.'),
  ('kraslice', 'V', 'brown Easter eggs with scratched white patterns in a little nest.'),
  ('pohled_rim', 'V', 'a picture postcard lying slightly tilted, one corner slightly bent, a white border, showing a painted view of St Peter\'s Square in Rome seen from the square itself: the tall Egyptian obelisk in the centre of the square, Bernini\'s curved colonnades with statues on both sides, and behind them the front of St Peter\'s Basilica with its great dome under a blue sky. No river, no bridge, no water. No letters, no writing.'),
 ], copy={'dopis_hospodyne': OBALKA}),

O('brodek', [
  ('pozadi', 'S', """Scene: Brodek on a rainy April day, the river Lučina is rising, seen from slightly above like a stage set.
Overcast and wet, puddles everywhere, but do not draw any falling rain (the game adds the rain itself).
Layout: at the top the far bank with a little school (about 22 %); across the middle the river with a narrow wooden footbridge; at about 46 % on the left a fisherman\'s spot with a boat; at about 50 % on the right a willow over a deep pool; at about 70 % on the left a mill with a waterwheel; at about 68 % on the right an inn; at the bottom (about 80 %) a muddy bank with reeds."""),
  ('voda1', 'E', 'the river has risen: the brown water almost touches the planks of the wooden footbridge and spills a little over both banks. Everything else stays as it is.'),
  ('voda2', 'E', 'the river has flooded: the wooden footbridge is under water, only the tops of its railings stick out of the brown water. The water spills over the banks up to the fisherman\'s spot and around the willow. Everything else stays as it is.'),
  ('voda3', 'E', 'a big flood: the footbridge has disappeared under the brown water, the water reaches the walls of the mill and the inn and covers the paths, a plank and a barrel float in it. Everything else stays as it is.'),
  ('ucitelka', 'P', 'the teacher, a young woman with an umbrella, standing on the far bank.'),
  ('rybar', 'P', 'a bearded fisherman in a rain hat and oilskin, holding a fishing rod.'),
  ('vodnik', 'P', 'a water goblin with green skin, a dripping red waistcoat, a top hat and a pipe, grumpy in the rain.'),
  ('mlynar', 'P', 'the miller in a floury cap, worried about the flood.'),
  ('hostinska', 'P', 'the innkeeper, a red-haired woman with a pot of lard.'),
  ('kachna', 'F', 'a white duck paddling in brown floodwater.'),
  ('holinky', 'V', 'a parcel in brown paper in the shape of two rubber boots.'),
  ('psani', 'V', 'a soggy envelope with runny ink stains and a reed leaf stuck to it.'),
  ('sadlo', 'V', 'a small clay pot of white lard.'),
 ], copy={'telegram': TELEGRAM, 'dopis': OBALKA},
 vyrez=[('voda1.png', '0', '14', '100', '70'), ('voda2.png', '0', '12', '100', '78'), ('voda3.png', '0', '10', '100', '90')]),

O('stirovice', [
  ('pozadi', 'S', """Scene: Štírovice on St George\'s day in April, a spring path between meadows, seen from slightly above like a stage set.
Layout: across the top (about 20 %) cottages, a little church and a linden tree with a paper kite stuck in it; across the middle two rows of four big grey stones along the path (at about 50 % and 66 % of the height, evenly spaced from left to right)."""),
  ('babicka', 'P', 'an old grandmother looking for something, bent down, a hand on her back.'),
  ('kostelnik', 'P', 'the village sexton, a thin clean-shaven elderly layman, bald on top with a grey fringe of hair and no hat, in a plain dark-brown everyday jacket and waistcoat (no cassock, no clerical collar, no biretta, he is not a priest), turning out his empty coat pockets in dismay. No keys anywhere: no key ring, nothing on his belt.'),
  ('jirik', 'P', 'Jiřík, a boy in a flat cap, empty-handed, pointing sadly up at something above him (his paper kite is stuck in a tree and its string is gone). Nothing in his hands: no string, no reel, no stick.'),
  ('hajny', 'P', 'the gamekeeper with an empty mouth where his pipe should be, patting his pockets.'),
  ('k1', 'M', 'a big grey stone in the grass, a little mossy.'),
  ('stir', 'M', 'a small brown scorpion crawling out from under a grey stone.'),
  ('uzovka', 'M', 'a grass snake with yellow spots crawling out from under a grey stone.'),
  ('ropucha', 'M', 'a big grey mossy stone in the grass, lifted a little on one side, and a small brown toad crawling out from the dark hollow under it. The stone is the main object and fills most of the circle; the toad is small, about a quarter of the width of the stone, and stays partly under its edge. The toad is not sitting on top of the stone.'),
  ('jesterka', 'M', 'a big grey mossy stone in the grass, lifted a little on one side, and a small slim green lizard slipping out from the dark hollow under it. The stone is the main object and fills most of the circle; the lizard is small, its body without the tail about a quarter of the width of the stone, the tail still hidden under its edge. The lizard is not lying on top of the stone.'),
  ('provazek', 'V', 'a long kite string wound on a wooden stick.'),
  ('dymka', 'V', 'a carved wooden pipe with a bowl shaped like an acorn.'),
 ], copy={'dopis_babicka': OBALKA, 'prsten': PRSTEN, 'klic': KLIC},
 mapa=[('k1.png', 'cil', f'k{i}', '') for i in range(2, 9)]
      + [('k1.png', 'cil', f'k{i}', '🪨') for i in range(1, 9)]
      + [('stir.png', 'cil', k, '🦂') for k in ('k1', 'k6')]
      + [('uzovka.png', 'cil', k, '🐍') for k in ('k2', 'k5')]
      + [('ropucha.png', 'cil', k, '🐸') for k in ('k3', 'k8')]
      + [('jesterka.png', 'cil', k, '🦎') for k in ('k4', 'k7')],
 notes=['Osm kamenů má jeden obrázek, zvířátka pod nimi mají každé svůj.']),

O('hejrupov', [
  ('pozadi', 'S', """Scene: Hejrupov on the last evening of April, an orange evening sky, seen from slightly above like a stage set.
Layout: an open village green fills the picture. At about 27 %: an old men\'s bench on the left, a fire station on the right, and between them across the upper green a very long peeled maypole lies flat on the grass from left to right, with a small green spruce top, a wreath and colourful ribbons at its right end. The maypole rests directly on the ground along its whole length, with no trestles, stands or supports under it. In the centre at about 50 % a big tall stack of firewood for the witch-burning bonfire, a smithy on the left and a gang of boys\' corner on the right. At about 73 % a farmhouse on the left and an inn on the right, with one long wooden table and two benches on the paving in front of the inn door. No other tables, chairs or benches anywhere, nothing standing next to the trees."""),
  ('maj_stoji', 'E', 'the maypole is now erected. It stands upright and very tall in the middle of the upper green, between the old men\'s bench and the fire station, with its green spruce top, the wreath and the colourful ribbons high up against the evening sky. The grass where it lay is now empty. Everything else stays as it is.'),
  ('hori', 'E', '@maj_stoji.png the big stack of firewood in the centre burns as a bright witch-burning bonfire, tall orange flames and sparks rising into the evening sky, a little straw witch doll on top. The standing maypole and everything else stay as they are.'),
  ('dedove', 'F', 'three old grandfathers with wooden poles, leaning on them and chatting.'),
  ('hasici', 'F', 'three volunteer firemen in helmets with a wooden ladder.'),
  ('kovar', 'P', 'the blacksmith with a coil of thick rope over his shoulder.'),
  ('kluci', 'F', 'four boys shouting with their hands around their mouths, excited.'),
  ('maj', 'M', 'a tall maypole lying on the ground, a green spruce top with a wreath and colourful ribbons.'),
  ('hranice', 'M', 'a big stack of firewood for a bonfire.'),
  ('maj_vztycen', 'M', 'a tall maypole standing upright, a green spruce top with a wreath and colourful ribbons at the top.'),
  ('hranice_hori', 'M', 'a big witch-burning bonfire blazing brightly, tall orange flames and sparks, a little straw witch doll on top.'),
  ('sedlak', 'P', 'a farmer with a bundle of straw under his arm.'),
  ('hospodska', 'P', 'the innkeeper, a sturdy woman, with a tray of beer mugs, impatient.'),
  ('slama', 'V', 'a bundle of golden straw tied with twine.'),
  ('carodejnice', 'V', 'a straw witch doll with a headscarf and a little broom.'),
  ('dopis_kluci', 'V', 'a picture postcard lying slightly tilted, one corner slightly bent, a white border, showing a painted view of a Prague street around 1930 with a red and cream tram, old houses and the Prague Castle in the distance. No letters, no writing.'),
 ], copy={'dopis_dedove': OBALKA, 'dopis_hasici': OBALKA, 'dopis_kovar': OBALKA},
 vyrez=[('maj_stoji.png', '0', '0', '100', '42'), ('hori.png', '22', '18', '78', '64')],
 mapa=[('maj_vztycen.png', 'cil', 'maj', '🎄'), ('hranice_hori.png', 'cil', 'hranice', '🔥')]),

O('snekov', [
  ('pozadi', 'S', """Scene: Šnekov on the first of May, a sleepy little town where nobody hurries, seen from slightly above like a stage set. The houses have spiral roofs like snail shells.
Layout: at about 33 % on the left a town hall with a clock that has only an hour hand; at about 33 % on the right a post office; at about 48 % in the centre a start line of a tiny racetrack with little flags; at about 66 % on the left a neat lawn with a big snail shell on it; at about 68 % on the right a bench."""),
  ('starosta', 'P', 'Mayor Loudal, a very old thin man with a long white beard and a tall old-fashioned hat, a quill pen in his hand, signing very carefully, half asleep.'),
  ('postmistr', 'P', 'the postmaster, a plump bald man with a big walrus moustache and a postal cap, in no hurry at all, sipping tea from a big cup.'),
  ('rozhodci', 'P', 'the race judge with a stopwatch, a whistle and a checked cap.'),
  ('trenerka', 'P', 'Mrs Hlemýžďová the snail trainer, an energetic woman with a whistle and a lettuce leaf.'),
  ('blesk', 'M', 'a big glossy snail shell with a snail hiding inside, a tiny number ribbon on it (no numbers).'),
  ('blesk_vzhuru', 'M', 'a big glossy snail crawling out of its shell, wide awake and ready to race, stretching its feelers, a tiny number ribbon on its shell (no numbers).'),
  ('lavicka', 'M', 'a wooden bench with a spiral pattern on the backrest.'),
  ('zadost', 'V', 'a sheet of paper with an empty line for a signature, no letters.'),
  ('salat', 'V', 'a fresh head of lettuce in a little crate.'),
  ('prihlaska', 'V', 'a small form on a clipboard with a little snail drawing, no letters.'),
  ('povoleni', 'V', 'a sheet of paper with a huge curly ink signature taking up half the page, no letters.'),
  ('pistole', 'V', 'a small toy starting pistol, wrapped in paper with an old stamp.'),
 ], mapa=[('blesk_vzhuru.png', 'cil', 'blesk', '🐌')]),

O('florianov', [
  ('pozadi', 'S', """Scene: Floriánov on St Florian\'s day in May, blue sky, seen from slightly above like a stage set. A row of buildings across the top: a smithy, a carpenter\'s workshop, a cottage and a parish house (left to right, at about 28 %).
In the middle row (about 53 %): a well on the left, a little bell tower in the centre and a stone statue of St Florian pouring water from a bucket on the right. At the bottom (about 75 %) the mayor\'s spot on the left and a locked fire station on the right."""),
  ('kovarna_hori', 'E', 'the smithy at the top left is on fire: bright orange flames burst from its roof and thick grey smoke rises into the sky. Everything else stays as it is.'),
  ('kovarna_ohorela', 'E', 'the fire at the smithy at the top left has just been put out: its roof is scorched black with some tiles missing and charred rafters showing, the walls under the roof are sooty and wet, a thin wisp of grey smoke still rises. There is no fire and there are no flames anywhere in the picture. Everything else stays as it is.'),
  ('truhlarna_hori', 'E', 'the carpenter\'s workshop at the top, second from the left, is on fire: bright orange flames burst from its roof and thick grey smoke rises into the sky. Everything else stays as it is.'),
  ('chalupa_hori', 'E', 'the cottage at the top, second from the right, is on fire: bright orange flames burst from its roof and thick grey smoke rises into the sky. Everything else stays as it is.'),
  ('fara_hori', 'E', 'the parish house at the top right is on fire: bright orange flames burst from its roof and thick grey smoke rises into the sky. Everything else stays as it is.'),
  ('zbrojnice_otevrena', 'E', 'the fire station at the bottom right is unlocked: its big wooden doors stand wide open and the open padlock hangs on one of them, the station inside is dark and empty because the fire engine has left. Everything else stays as it is.'),
  ('kovarna', 'M', 'a village smithy with smoke and a few small flames coming from the roof.'),
  ('kovarna_uhasena', 'M', 'a village smithy just after a fire was put out: wet blackened roof beams, a little white steam and smoke rising, no flames.'),
  ('truhlarna', 'M', 'a carpenter\'s workshop with planks stacked outside.'),
  ('chalupa', 'M', 'a small cottage with a thatched roof and a sleeping cat on the window sill.'),
  ('fara', 'M', 'a parish house with a little garden.'),
  ('studna', 'M', 'a village well with a wooden bucket.'),
  ('zvonice', 'M', 'a little wooden bell tower with a rope.'),
  ('florian', 'M', 'a stone statue of St Florian as a Roman soldier pouring a bucket of water on a burning house.'),
  ('starosta', 'P', 'the mayor, a portly man with a big key on a chain around his neck, holding a beer.'),
  ('velitel', 'P', 'the fire brigade commander in a brass helmet with a moustache, shouting orders.'),
  ('vedro', 'V', 'a wooden bucket full of cold water.'),
 ], copy={'dopis_starosta': OBALKA, 'klic': KLIC},
 notes=['Hořící budovy jsou upravené scény (požár přeskakuje z domu na dům). Mokrý dům se ukáže jako odznak u medailonu.'],
 vyrez=[('kovarna_hori.png', '0', '0', '24', '28'), ('kovarna_ohorela.png', '0', '0', '24', '28'), ('truhlarna_hori.png', '25', '0', '51', '28'), ('chalupa_hori.png', '52', '0', '76', '28'), ('fara_hori.png', '77', '0', '100', '28'), ('zbrojnice_otevrena.png', '50', '62', '100', '100')],
 mapa=[('kovarna_uhasena.png', 'cil', 'kovarna', '💨')]),

O('zapomnenice', [
  ('pozadi', 'S', """Scene: Dolní Zapomněnice on a May morning, seen from slightly above like a stage set.
Layout: at about 19 % in the centre a wooden bell tower; at about 40 % on the left a church; at about 40 % on the right a windmill; at about 62 % on the left a washing line with laundry; at about 68 % in the centre the village green; at about 66 % on the right a well. Little paper notes hang on the fences (blank)."""),
  ('zvon', 'M', 'a wooden bell tower with a big bronze bell.'),
  ('mlynar', 'P', 'the miller dressed by mistake as a priest: a burly man with a black beard in a black priest\'s cassock, standing at a pulpit, his hands and forearms white with flour up to the elbows, confused.'),
  ('farar', 'P', 'the priest dressed by mistake as a miller: a thin elderly clean-shaven man in white floury miller\'s clothes and a floury cap, a sack of grain on his shoulder, a rosary with a small cross around his neck, confused.'),
  ('zenich', 'P', 'Vašek the groom in a wedding suit with a flower in his buttonhole, scratching his head, forgetful.'),
  ('nevesta', 'P', 'Bára the bride, a young woman with chestnut hair in a braid, in a simple light dress and no veil, hopeful, a little worried.'),
  ('nevesta_zavoj', 'P', 'Bára the bride, the same young woman with chestnut hair in a braid, now wearing a long white lace veil, happy and radiant.'),
  ('babka', 'P', 'an old woman by a well, holding a handkerchief with a knot in it.'),
  ('zavoj', 'V', 'a light parcel with white lace peeking out.'),
  ('oznameni', 'V', 'a small wedding announcement card with a drawn photo of a couple, no letters.'),
  ('cedulka_farar', 'V', 'a small wooden name tag on a string, blank.'),
  ('kapesnik', 'V', 'a white handkerchief with a knot tied in one corner.'),
 ], copy={'prsteny': PRSTEN, 'dopis': OBALKA},
 mapa=[('cedulka_farar.png', 'karta', 'cedulka_mlynar', ''), ('nevesta_zavoj.png', 'cil', 'nevesta', '👰')]),

O('jelenihraz', [
  ('pozadi', 'S', """Scene: Jelení Hráz in the Šumava forest in May, seen from slightly above like a stage set. A lake with a stone dam at the top left; from there a narrow log-driving canal with floating logs zigzags down the picture to a weir at the bottom.
Along the left edge, one below another: a sawmill (about 34 %), a gamekeeper\'s lodge (about 50 %), an inn (about 66 %) and a raftsman\'s hut by the weir (about 82 %). Spruce forest on both sides; the canal runs down the middle and right part of the picture."""),
  ('hraz', 'M', 'a stone dam with a wooden sluice holding back a mountain lake.'),
  ('kanal', 'M', 'a narrow wooden canal with logs floating in it.'),
  ('pilar', 'P', 'the sawmill man with a big saw on his shoulder and sawdust in his hair.'),
  ('hajna', 'P', 'the gamekeeper\'s wife with a long hook pole, waiting on the bank.'),
  ('hospodsky', 'P', 'the innkeeper, a man, with a long pole and a thirsty look.'),
  ('vorar', 'P', 'an old bearded raftsman with a long pole and a felt hat.'),
  ('list', 'V', 'a long saw blade wrapped in canvas.'),
  ('truhla', 'V', 'a wooden dowry chest sealed with pitch.'),
  ('sud', 'V', 'a wooden beer barrel.'),
 ], copy={'avizo_pila': TELEGRAM, 'avizo_hajovna': TELEGRAM, 'avizo_ves': TELEGRAM},
 mapa=[('list.png', 'cil', f'pl_list{i}', '') for i in (2, 3, 4)]
      + [('truhla.png', 'cil', f'pl_truhla{i}', '') for i in (2, 3, 4)]
      + [('sud.png', 'cil', f'pl_sud{i}', '') for i in (2, 3, 4)],
 notes=['Zásilky plující kanálem mají stejné obrázky jako v brašně.']),

O('janskybrod', [
  ('pozadi', 'S', """Scene: Jánský Brod in May after a flood, seen from slightly above like a stage set. A wide flooded river runs across the middle of the picture from left to right. The top and bottom are grassy banks.
On the right in the middle of the river stands a stone pier of a broken bridge with a statue of St John of Nepomuk and five golden stars above his head. A little ferry landing on each bank in the centre."""),
  ('drbna', 'P', 'Mrs Hyková the village gossip, an old woman with a big shawl, a nosy smile and a hand cupped to her ear.'),
  ('koza', 'F', 'a white goat chewing a piece of paper.'),
  ('pecet', 'V', 'a folded letter sealed with a big red wax seal.'),
  ('prevoznik', 'P', 'the old ferryman with a straw hat sitting on the river bank (not in a boat), holding a roll of white bandage for his sore leg, his long ferry pole leaning against his shoulder, a rueful but friendly smile.'),
  ('lod', 'M', 'a small wooden rowing boat at a little landing.'),
  ('socha', 'M', 'a stone statue of St John of Nepomuk with five golden stars around his head, standing on a bridge pier.'),
  ('farar', 'P', 'the parish priest waiting on the bank, a hand shading his eyes.'),
  ('sedlak', 'P', 'a farmer with an empty rope, waiting for his goat.'),
  ('dcera', 'P', 'the gossip\'s daughter, a young woman with a baby in her arms.'),
  ('dopis_dcera', 'V', 'an old picture postcard showing the stone Charles Bridge in Prague with its row of baroque statues, in front the statue of St John of Nepomuk with a halo of five golden stars, Prague Castle on the hill behind. No readable text.'),
 ], copy={'dopis_prevoznik': OBALKA},
 mapa=[('drbna.png', 'cil', 'drbna_L', ''), ('drbna.png', 'cil', 'drbna_P', ''), ('koza.png', 'cil', 'koza_L', ''), ('koza.png', 'cil', 'koza_P', ''),
       ('pecet.png', 'cil', 'pecet_L', ''), ('pecet.png', 'cil', 'pecet_P', ''), ('lod.png', 'cil', 'lod_L', ''), ('lod.png', 'cil', 'lod_P', '')],
 notes=['Drbna, koza, dopis s pečetí a loďka jsou na obou březích, každý má jeden obrázek.', 'Převozník si v příběhu ovazuje nohu a loďku půjčuje tobě, proto sedí na břehu, ne v loďce. Pohled pro dceru ukazuje Karlův most se svatým Janem, o tom mluví text.']),
]
